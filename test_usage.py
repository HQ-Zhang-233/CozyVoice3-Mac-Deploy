
from cosyvoice_service import CosyVoiceService
import os

def main():
    # Initialize service
    print("Initializing CosyVoice Service...")
    try:
        service = CosyVoiceService()
    except Exception as e:
        print(f"Failed to initialize service: {e}")
        return

    # Define test parameters
    text = "你好，这是CozyVoice3在Mac M4上的测试运行。希望你能听到清晰的声音。"
    prompt_audio = "CosyVoice/asset/zero_shot_prompt.wav"
    prompt_text = "希望你以后能够做的比我还好呦。" # Text corresponding to the prompt audio
    output_file = "test_output.wav"

    # Check if prompt audio exists
    if not os.path.exists(prompt_audio):
        print(f"Warning: Prompt audio not found at {prompt_audio}")
        return

    # Run cloning
    print("Starting voice cloning...")
    try:
        output_path = service.clone_voice(text, prompt_audio, prompt_text, output_file)
        print(f"Success! Audio generated at: {output_path}")
    except Exception as e:
        print(f"Error during voice cloning: {e}")

if __name__ == "__main__":
    main()
