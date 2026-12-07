from functools import lru_cache
from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer


MODEL_NAME = "all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384
MAX_SEQUENCE_LENGTH = 256

MODEL_DIR = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "all-MiniLM-L6-v2-onnx"
)


@lru_cache(maxsize=1)
def load_onnx_resources():

    print("Loading SkillMind ONNX embedding resources...")

    if not MODEL_DIR.exists():
        raise FileNotFoundError(
            f"ONNX model directory not found: {MODEL_DIR}"
        )

    tokenizer_path = MODEL_DIR / "tokenizer.json"
    model_path = MODEL_DIR / "model.onnx"

    if not tokenizer_path.exists():
        raise FileNotFoundError(
            f"Tokenizer not found: {tokenizer_path}"
        )

    if not model_path.exists():
        raise FileNotFoundError(
            f"ONNX model not found: {model_path}"
        )

    # Lightweight tokenizer. Does not require PyTorch.
    tokenizer = Tokenizer.from_file(
        str(tokenizer_path)
    )

    tokenizer.enable_truncation(
        max_length=MAX_SEQUENCE_LENGTH
    )

    pad_id = tokenizer.token_to_id("[PAD]")

    if pad_id is None:
        raise ValueError(
            "PAD token was not found in the tokenizer."
        )

    tokenizer.enable_padding(
        pad_id=pad_id,
        pad_token="[PAD]"
    )

    # Configure ONNX Runtime.
    session_options = ort.SessionOptions()

    session_options.intra_op_num_threads = 1
    session_options.inter_op_num_threads = 1

    session_options.execution_mode = (
        ort.ExecutionMode.ORT_SEQUENTIAL
    )

    session = ort.InferenceSession(
        str(model_path),
        sess_options=session_options,
        providers=["CPUExecutionProvider"]
    )

    print("SkillMind ONNX embedding resources loaded.")

    return tokenizer, session


class SkillEmbeddingEngine:

    def __init__(self):

        self.tokenizer, self.session = (
            load_onnx_resources()
        )

        self.input_names = {
            item.name
            for item in self.session.get_inputs()
        }

    def encode(self, texts):

        if not texts:
            return np.empty(
                (0, EMBEDDING_DIMENSION),
                dtype=np.float32
            )

        if isinstance(texts, str):
            texts = [texts]

        texts = [
            str(text)
            for text in texts
        ]

        # Tokenization
        encodings = self.tokenizer.encode_batch(
            texts
        )

        input_ids = np.array(
            [encoding.ids for encoding in encodings],
            dtype=np.int64
        )

        attention_mask = np.array(
            [
                encoding.attention_mask
                for encoding in encodings
            ],
            dtype=np.int64
        )

        token_type_ids = np.array(
            [
                encoding.type_ids
                for encoding in encodings
            ],
            dtype=np.int64
        )

        available_inputs = {
            "input_ids": input_ids,
            "attention_mask": attention_mask,
            "token_type_ids": token_type_ids
        }

        inputs = {
            name: available_inputs[name]
            for name in self.input_names
            if name in available_inputs
        }

        # ONNX inference
        hidden_states = self.session.run(
            None,
            inputs
        )[0]

        # Mean pooling
        mask = attention_mask.astype(
            np.float32
        )[:, :, np.newaxis]

        summed = np.sum(
            hidden_states * mask,
            axis=1
        )

        counts = np.maximum(
            np.sum(mask, axis=1),
            1e-9
        )

        embeddings = summed / counts

        # L2 normalization
        norms = np.linalg.norm(
            embeddings,
            axis=1,
            keepdims=True
        )

        embeddings = embeddings / np.maximum(
            norms,
            1e-12
        )

        return embeddings.astype(
            np.float32
        )

    def compare(self, query, candidates):

        if not candidates:
            return np.array(
                [],
                dtype=np.float32
            )

        query_embedding = self.encode(
            [query]
        )[0]

        candidate_embeddings = self.encode(
            candidates
        )

        scores = np.dot(
            candidate_embeddings,
            query_embedding
        )

        return scores.astype(
            np.float32
        )