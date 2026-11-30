"""CLIP-based landmark image retrieval for LANDMARKLENS."""
from __future__ import annotations
import io
from dataclasses import dataclass
from PIL import Image, ImageOps
try:
    import torch
    from transformers import CLIPProcessor, CLIPModel
    CLIP_AVAILABLE = True
except Exception:
    CLIP_AVAILABLE = False
MODEL_ID = "openai/clip-vit-base-patch32"
CONFIDENCE_THRESHOLD = 0.20
MIN_MARGIN = 0.01
@dataclass
class RecognitionResult:
    matched: bool; landmark: dict | None; confidence: float
    runner_up: str | None; runner_up_confidence: float; message: str
class LandmarkDetector:
    def __init__(self):
        if not CLIP_AVAILABLE:
            raise RuntimeError("Recognition dependencies are unavailable. Install requirements.txt and restart.")
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        try:
            self.processor = CLIPProcessor.from_pretrained(MODEL_ID)
            self.model = CLIPModel.from_pretrained(MODEL_ID).to(self.device)
            self.model.eval()
        except Exception as exc:
            raise RuntimeError("The recognition model could not be loaded. Check internet access, storage, and package installation.") from exc
    def _load_image(self, uploaded_file):
        try:
            uploaded_file.seek(0)
            image = Image.open(io.BytesIO(uploaded_file.read()))
            image = ImageOps.exif_transpose(image).convert("RGB")
            if image.width < 64 or image.height < 64:
                raise ValueError("Image resolution is too low for reliable recognition.")
            return image
        except Exception as exc:
            raise ValueError("The file could not be read as a valid JPG, JPEG, or PNG photograph.") from exc
    def identify(self, uploaded_file, landmarks):
        if not landmarks:
            return RecognitionResult(False,None,0.0,None,0.0,"The landmark reference database is empty.")
        image=self._load_image(uploaded_file)
        prompts=[x["reference_prompt"] for x in landmarks]
        inputs=self.processor(text=prompts,images=image,return_tensors="pt",padding=True).to(self.device)
        with torch.no_grad():
            out=self.model(**inputs)
            ie=out.image_embeds/out.image_embeds.norm(dim=-1,keepdim=True)
            te=out.text_embeds/out.text_embeds.norm(dim=-1,keepdim=True)
            scores=(ie@te.T).squeeze(0).cpu().tolist()
        ranked=sorted(zip(landmarks,scores),key=lambda x:x[1],reverse=True)
        best,score=ranked[0]; runner,rscore=ranked[1] if len(ranked)>1 else (None,0.0)
        if score<CONFIDENCE_THRESHOLD or (runner and score-rscore<MIN_MARGIN):
            return RecognitionResult(False,None,score,runner["name"] if runner else None,rscore,
              "No confident landmark match was found. Try a clearer, well-lit photograph showing more of the landmark.")
        return RecognitionResult(True,best,score,runner["name"] if runner else None,rscore,"Landmark identified with sufficient similarity.")
