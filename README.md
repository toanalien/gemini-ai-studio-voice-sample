# Script Tạo 30 Audio Files Với Các Giọng Đọc Khác Nhau

Script Python để tự động tạo 30 file audio tiếng Việt, mỗi file khoảng 1 phút, sử dụng Gemini TTS API với 30 giọng đọc khác nhau.

## 📋 Các File Trong Project

- **`generate_voice_samples.py`** - Script chính để tạo tất cả 30 file audio
- **`test_script.py`** - Script test với 2 giọng để kiểm tra trước
- **`example-code.py`** - Code mẫu gốc từ Gemini
- **`requirements.txt`** - Dependencies cần cài đặt

## 🚀 Cài Đặt Nhanh

### Cách 1: Sử dụng Docker (Khuyến nghị)

#### Build Docker image

```bash
docker build -t voice-generator .
```

#### Chạy với Docker - Test 2 giọng

```bash
docker run --rm \
  -e GEMINI_API_KEY='your-gemini-api-key-here' \
  -v $(pwd)/output_test:/app/output_test \
  voice-generator python test_script.py
```

#### Chạy với Docker - Full 30 giọng

```bash
docker run --rm \
  -e GEMINI_API_KEY='your-gemini-api-key-here' \
  -v $(pwd)/output:/app/output \
  voice-generator
```

> **Giải thích:**
> - `-e GEMINI_API_KEY='...'` - Truyền API key vào container
> - `-v $(pwd)/output:/app/output` - Mount thư mục output để lưu file ra máy host
> - `--rm` - Tự động xóa container sau khi chạy xong

---

### Cách 2: Chạy trực tiếp với Python

#### Bước 1: Cài đặt dependencies

```bash
pip install -r requirements.txt
```

#### Bước 2: Thiết lập API Key

```bash
export GEMINI_API_KEY='your-gemini-api-key-here'
```

> **Lưu ý**: Lấy API key tại [Google AI Studio](https://aistudio.google.com/apikey)

#### Bước 3: Test với 2 giọng trước

```bash
python test_script.py
```

File test sẽ tạo thư mục `output_test/` với 2 file audio.

#### Bước 4: Chạy full 30 giọng

```bash
python generate_voice_samples.py
```

## 📁 Kết Quả

Script tạo thư mục `output/` chứa 30 file WAV:

```
output/
├── zephyr_bright.wav          (Giọng Zephyr - Bright)
├── puck_upbeat.wav            (Giọng Puck - Upbeat)
├── charon_informative.wav     (Giọng Charon - Informative)
├── kore_firm.wav              (Giọng Kore - Firm)
├── fenrir_excitable.wav       (Giọng Fenrir - Excitable)
├── leda_youthful.wav          (Giọng Leda - Youthful)
├── orus_firm.wav              (Giọng Orus - Firm)
├── aoede_breezy.wav           (Giọng Aoede - Breezy)
├── callirrhoe_easy_going.wav  (Giọng Callirrhoe - Easy-going)
├── autonoe_bright.wav         (Giọng Autonoe - Bright)
├── enceladus_breathy.wav      (Giọng Enceladus - Breathy)
├── iapetus_clear.wav          (Giọng Iapetus - Clear)
├── umbriel_easy_going.wav     (Giọng Umbriel - Easy-going)
├── algieba_smooth.wav         (Giọng Algieba - Smooth)
├── despina_smooth.wav         (Giọng Despina - Smooth)
├── erinome_clear.wav          (Giọng Erinome - Clear)
├── algenib_gravelly.wav       (Giọng Algenib - Gravelly)
├── rasalgethi_informative.wav (Giọng Rasalgethi - Informative)
├── laomedeia_upbeat.wav       (Giọng Laomedeia - Upbeat)
├── achernar_soft.wav          (Giọng Achernar - Soft)
├── alnilam_firm.wav           (Giọng Alnilam - Firm)
├── schedar_even.wav           (Giọng Schedar - Even)
├── gacrux_mature.wav          (Giọng Gacrux - Mature)
├── pulcherrima_forward.wav    (Giọng Pulcherrima - Forward)
├── achird_friendly.wav        (Giọng Achird - Friendly)
├── zubenelgenubi_casual.wav   (Giọng Zubenelgenubi - Casual)
├── vindemiatrix_gentle.wav    (Giọng Vindemiatrix - Gentle)
├── sadachbia_lively.wav       (Giọng Sadachbia - Lively)
├── sadaltager_knowledgeable.wav (Giọng Sadaltager - Knowledgeable)
└── sulafat_warm.wav           (Giọng Sulafat - Warm)
```

## ✨ Tính Năng

- ✅ **Tự động sinh nội dung** - Gemini API tạo tin tức tiếng Việt đa dạng
- ✅ **30 giọng đọc khác nhau** - Mỗi giọng có phong cách riêng
- ✅ **Progress tracking** - Hiển thị tiến trình chi tiết
- ✅ **Error handling** - Xử lý lỗi gracefully
- ✅ **Auto WAV conversion** - Tự động convert sang định dạng WAV
- ✅ **Rate limit protection** - Delay giữa các request

## ⏱️ Thời Gian & Chi Phí

- **Thời gian chạy**: Khoảng 2-3 phút cho 30 giọng
- **API calls**: 60 requests (30 text generation + 30 TTS)
- **Yêu cầu**: Kết nối internet ổn định

## 🎯 Cách Hoạt Động

1. **Tạo nội dung**: Gemini API sinh tin tức tiếng Việt ngẫu nhiên (200-250 từ)
2. **Chuyển đổi TTS**: Gemini TTS API đọc nội dung với giọng chỉ định
3. **Lưu file**: Audio được lưu dạng WAV với tên `{giọng}_{phong_cách}.wav`

## 📝 Ví Dụ Output

```bash
$ python generate_voice_samples.py
============================================================
SCRIPT TẠO 30 FILE AUDIO VỚI CÁC GIỌNG ĐỌC KHÁC NHAU
============================================================

✓ Thư mục output: output/

[1/30] Xử lý giọng: Zephyr (Bright)
  → Đang tạo nội dung tin tức...
  → Đã tạo nội dung: 234 từ
  → Đang tạo audio với giọng Zephyr...
✓ Đã lưu file: output/zephyr_bright.wav
✓ Hoàn thành 1/30

[2/30] Xử lý giọng: Puck (Upbeat)
...
```

## 🔧 Troubleshooting

### Lỗi: "Không tìm thấy GEMINI_API_KEY"

**Với Python:**
```bash
export GEMINI_API_KEY='your-api-key-here'
```

**Với Docker:**
```bash
docker run --rm -e GEMINI_API_KEY='your-key' ...
```

### Lỗi: Module 'google.genai' not found

```bash
pip install google-genai
```

### Docker: Permission denied khi tạo file

Thêm user permissions:
```bash
docker run --rm \
  -e GEMINI_API_KEY='your-key' \
  -v $(pwd)/output:/app/output \
  --user $(id -u):$(id -g) \
  voice-generator
```

## 📚 Tham Khảo

- [Gemini API Documentation](https://ai.google.dev/gemini-api/docs)
- [Google AI Studio](https://aistudio.google.com/)
