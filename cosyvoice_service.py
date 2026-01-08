
import sys
import os
import torch
import torchaudio

# Add CosyVoice and Matcha-TTS to sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), 'CosyVoice'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'CosyVoice/third_party/Matcha-TTS'))

from CosyVoice.cosyvoice.cli.cosyvoice import AutoModel

class CosyVoiceService:
    def __init__(self, model_path="pretrained_models/Fun-CosyVoice3-0.5B"):
        """
        Initialize the CosyVoice service with the specified model path.
        
        Args:
            model_path (str): Path to the pretrained model directory.
        """
        print(f"Loading CosyVoice model from {model_path}...")
        self.model_path = model_path
        # Check if model path exists
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model path not found: {model_path}. Please run download_model.py first.")
            
        self.cosyvoice = AutoModel(model_dir=model_path)
        self.sample_rate = self.cosyvoice.sample_rate
        print("Model loaded successfully.")

    def clone_voice(self, text: str, prompt_audio_path: str, prompt_text: str, output_path: str = "output.wav", stream: bool = False):
        """
        Clone voice using zero-shot inference.
        
        Args:
            text (str): The target text to be spoken.
            prompt_audio_path (str): Path to the reference audio file (3-10s recommended).
            prompt_text (str): The transcript of the reference audio.
            output_path (str): Path to save the generated audio.
            stream (bool): Whether to use streaming inference (default: False).
            
        Returns:
            str: Path to the generated audio file.
        """
        print(f"Generating audio for text: '{text}' using prompt from '{prompt_audio_path}'...")
        
        if not os.path.exists(prompt_audio_path):
            raise FileNotFoundError(f"Prompt audio not found: {prompt_audio_path}")

        # Use zero_shot inference
        # Fun-CosyVoice3-0.5B supports multilingual and cross-lingual zero-shot
        
        # Prepare the prompt text format if needed by specific model version
        # CosyVoice3 expects an instruction followed by <|endofprompt|> and then the prompt text.
        # If not present, we add a default instruction.
        full_prompt_text = prompt_text
        if "<|endofprompt|>" not in prompt_text:
             print("Adding default instruction to prompt text...")
             full_prompt_text = f"You are a helpful assistant.<|endofprompt|>{prompt_text}"

        results = self.cosyvoice.inference_zero_shot(
            tts_text=text,
            prompt_text=full_prompt_text,
            prompt_wav=prompt_audio_path,
            stream=stream
        )

        # Process results
        # If stream is False, results is a generator but yields once or chunks?
        # example.py iterates over it.
        
        final_audio = []
        for i, j in enumerate(results):
            final_audio.append(j['tts_speech'])

        if final_audio:
            # Concatenate if multiple chunks (though non-stream usually yields one or organized chunks)
            # But 'tts_speech' is a tensor.
            full_audio = torch.cat(final_audio, dim=1)
            torchaudio.save(output_path, full_audio, self.sample_rate)
            print(f"Audio saved to {output_path}")
            return output_path
        else:
            raise RuntimeError("No audio generated.")

if __name__ == "__main__":
    # Simple test
    # Create a dummy service to check initialization (will fail if model not downloaded yet)
    try:
        service = CosyVoiceService()
        print("Service initialized.")
    except Exception as e:
        print(f"Service initialization check failed (expected if model downloading): {e}")
