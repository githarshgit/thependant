import whisper


model = whisper.load_model("base")
result = model.transcribe("/Users/harsh_here_/Development/ThePendant/Test2.m4a",fp16=False)
print(result["language"])
