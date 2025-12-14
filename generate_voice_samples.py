#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script để tạo 30 file audio tiếng Việt với các giọng đọc khác nhau
sử dụng Gemini TTS API. Nội dung là tin tức ngẫu nhiên được tạo bởi Gemini.
"""

import base64
import mimetypes
import os
import re
import struct
from google import genai
from google.genai import types
from pathlib import Path
import time

# Danh sách 30 giọng đọc với tên và style
VOICES = [
    ("Zephyr", "Bright"),
    ("Puck", "Upbeat"),
    ("Charon", "Informative"),
    ("Kore", "Firm"),
    ("Fenrir", "Excitable"),
    ("Leda", "Youthful"),
    ("Orus", "Firm"),
    ("Aoede", "Breezy"),
    ("Callirrhoe", "Easy-going"),
    ("Autonoe", "Bright"),
    ("Enceladus", "Breathy"),
    ("Iapetus", "Clear"),
    ("Umbriel", "Easy-going"),
    ("Algieba", "Smooth"),
    ("Despina", "Smooth"),
    ("Erinome", "Clear"),
    ("Algenib", "Gravelly"),
    ("Rasalgethi", "Informative"),
    ("Laomedeia", "Upbeat"),
    ("Achernar", "Soft"),
    ("Alnilam", "Firm"),
    ("Schedar", "Even"),
    ("Gacrux", "Mature"),
    ("Pulcherrima", "Forward"),
    ("Achird", "Friendly"),
    ("Zubenelgenubi", "Casual"),
    ("Vindemiatrix", "Gentle"),
    ("Sadachbia", "Lively"),
    ("Sadaltager", "Knowledgeable"),
    ("Sulafat", "Warm"),
]

OUTPUT_DIR = "output"


def save_binary_file(file_name, data):
    """Lưu dữ liệu binary vào file"""
    f = open(file_name, "wb")
    f.write(data)
    f.close()
    print(f"✓ Đã lưu file: {file_name}")


def convert_to_wav(audio_data: bytes, mime_type: str) -> bytes:
    """Chuyển đổi audio data thành format WAV
    
    Args:
        audio_data: Raw audio data
        mime_type: Mime type của audio data
        
    Returns:
        Bytes object chứa WAV file
    """
    parameters = parse_audio_mime_type(mime_type)
    bits_per_sample = parameters["bits_per_sample"]
    sample_rate = parameters["rate"]
    num_channels = 1
    data_size = len(audio_data)
    bytes_per_sample = bits_per_sample // 8
    block_align = num_channels * bytes_per_sample
    byte_rate = sample_rate * block_align
    chunk_size = 36 + data_size

    header = struct.pack(
        "<4sI4s4sIHHIIHH4sI",
        b"RIFF",          # ChunkID
        chunk_size,       # ChunkSize
        b"WAVE",          # Format
        b"fmt ",          # Subchunk1ID
        16,               # Subchunk1Size (16 for PCM)
        1,                # AudioFormat (1 for PCM)
        num_channels,     # NumChannels
        sample_rate,      # SampleRate
        byte_rate,        # ByteRate
        block_align,      # BlockAlign
        bits_per_sample,  # BitsPerSample
        b"data",          # Subchunk2ID
        data_size         # Subchunk2Size
    )
    return header + audio_data


def parse_audio_mime_type(mime_type: str) -> dict[str, int]:
    """Parse bits per sample và rate từ MIME type string
    
    Args:
        mime_type: Audio MIME type string
        
    Returns:
        Dictionary với keys "bits_per_sample" và "rate"
    """
    bits_per_sample = 16
    rate = 24000

    parts = mime_type.split(";")
    for param in parts:
        param = param.strip()
        if param.lower().startswith("rate="):
            try:
                rate_str = param.split("=", 1)[1]
                rate = int(rate_str)
            except (ValueError, IndexError):
                pass
        elif param.startswith("audio/L"):
            try:
                bits_per_sample = int(param.split("L", 1)[1])
            except (ValueError, IndexError):
                pass

    return {"bits_per_sample": bits_per_sample, "rate": rate}


def generate_news_content(client, index: int) -> str:
    """Tạo nội dung tin tức tiếng Việt ngẫu nhiên bằng Gemini API
    
    Args:
        client: Gemini client
        index: Index của giọng (để tạo nội dung đa dạng)
        
    Returns:
        Nội dung tin tức tiếng Việt
    """
    print(f"  → Đang tạo nội dung tin tức...")
    
    prompt = f"""Hãy viết một bài tin tức tiếng Việt ngắn về một trong các chủ đề sau: công nghệ, khoa học, kinh tế, văn hóa, hoặc giáo dục. 
    
Yêu cầu:
- Độ dài: khoảng 200-250 từ (để khi đọc mất khoảng 1 phút)
- Nội dung phải tự nhiên, dễ nghe
- Không cần tiêu đề
- Viết như một bài tin tức thực sự
- Đa dạng chủ đề (bài thứ {index + 1})
- Chỉ trả về nội dung tin tức, không thêm gì khác

Hãy viết bài tin tức:"""

    response = client.models.generate_content(
        model="gemini-2.0-flash-exp",
        contents=prompt,
    )
    
    content = response.text.strip()
    word_count = len(content.split())
    print(f"  → Đã tạo nội dung: {word_count} từ")
    
    return content


def generate_audio_for_voice(client, voice_name: str, content: str, output_path: str):
    """Tạo audio file cho một giọng đọc cụ thể
    
    Args:
        client: Gemini client
        voice_name: Tên giọng đọc
        content: Nội dung text cần chuyển thành audio
        output_path: Đường dẫn file output
    """
    print(f"  → Đang tạo audio với giọng {voice_name}...")
    
    model = "gemini-2.5-pro-preview-tts"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=content),
            ],
        ),
    ]
    
    generate_content_config = types.GenerateContentConfig(
        temperature=1,
        response_modalities=["audio"],
        speech_config=types.SpeechConfig(
            voice_config=types.VoiceConfig(
                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                    voice_name=voice_name
                )
            )
        ),
    )

    # Collect all audio chunks
    audio_chunks = []
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        if (
            chunk.candidates is None
            or chunk.candidates[0].content is None
            or chunk.candidates[0].content.parts is None
        ):
            continue
            
        if (chunk.candidates[0].content.parts[0].inline_data and 
            chunk.candidates[0].content.parts[0].inline_data.data):
            inline_data = chunk.candidates[0].content.parts[0].inline_data
            audio_chunks.append((inline_data.data, inline_data.mime_type))

    # Save audio file
    if audio_chunks:
        data_buffer, mime_type = audio_chunks[0]
        file_extension = mimetypes.guess_extension(mime_type)
        
        if file_extension is None:
            file_extension = ".wav"
            data_buffer = convert_to_wav(data_buffer, mime_type)
            
        final_path = f"{output_path}{file_extension}"
        save_binary_file(final_path, data_buffer)
        return final_path
    else:
        print(f"  ✗ Không nhận được audio data")
        return None


def main():
    """Hàm main để tạo tất cả các file audio"""
    print("=" * 60)
    print("SCRIPT TẠO 30 FILE AUDIO VỚI CÁC GIỌNG ĐỌC KHÁC NHAU")
    print("=" * 60)
    print()
    
    # Kiểm tra API key
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("✗ Lỗi: Không tìm thấy GEMINI_API_KEY trong environment variables")
        print("  Hãy set API key: export GEMINI_API_KEY='your-api-key'")
        return
    
    # Tạo thư mục output
    Path(OUTPUT_DIR).mkdir(exist_ok=True)
    print(f"✓ Thư mục output: {OUTPUT_DIR}/")
    print()
    
    # Khởi tạo client
    client = genai.Client(api_key=api_key)
    
    # Xử lý từng giọng
    total = len(VOICES)
    success_count = 0
    
    for idx, (voice_name, voice_style) in enumerate(VOICES, 1):
        print(f"[{idx}/{total}] Xử lý giọng: {voice_name} ({voice_style})")
        
        try:
            # Tạo nội dung
            content = generate_news_content(client, idx - 1)
            
            # Tạo tên file
            safe_name = voice_name.lower()
            safe_style = voice_style.lower().replace("-", "_")
            file_base = f"{OUTPUT_DIR}/{safe_name}_{safe_style}"
            
            # Tạo audio
            result = generate_audio_for_voice(client, voice_name, content, file_base)
            
            if result:
                success_count += 1
                print(f"✓ Hoàn thành {idx}/{total}")
            
            print()
            
            # Delay nhỏ để tránh rate limit
            if idx < total:
                time.sleep(1)
                
        except Exception as e:
            print(f"✗ Lỗi khi xử lý giọng {voice_name}: {e}")
            print()
            continue
    
    # Tổng kết
    print("=" * 60)
    print(f"HOÀN THÀNH: Đã tạo {success_count}/{total} file audio")
    print(f"Thư mục: {OUTPUT_DIR}/")
    print("=" * 60)


if __name__ == "__main__":
    main()
