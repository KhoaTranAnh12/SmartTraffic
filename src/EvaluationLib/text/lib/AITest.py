from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline, logging

logging.set_verbosity_error()

model_dir="../models"
tokenizer = AutoTokenizer.from_pretrained(model_dir)
model = AutoModelForTokenClassification.from_pretrained(model_dir)
ner_pipeline_obj = pipeline(
    "ner",
    model=model,
    tokenizer=tokenizer,
    aggregation_strategy="simple"
)

def NERTest(text: str):
    results = ner_pipeline_obj(text)
    target_tags = ["VELOCITY", "LOCATION", "OBSTACLE", "FLOOD", "POLICE", "JAM"]
    output = {}

    for tag in target_tags:
        tag_results = []
        for r in results:
            entity = r["entity_group"].upper()
            if entity.startswith("B-") or entity.startswith("I-"):
                entity = entity.split("-")[-1]
            if entity == tag:
                tag_results.append(r)

        if tag_results:
            best = max(tag_results, key=lambda x: x["score"])
            output[tag] = {
                "text": best["word"],
                "score": float(best["score"])
            }
        else:
            output[tag] = {"text": None, "score": 0.0}

    return output
    
if __name__ == "__main__":
    test_texts = [
        "đường nguyễn văn cừ đang kẹt xe nặng",
        "trên quốc lộ 1a bị ùn tắc một đoạn 2km",
        "giao thông thông thoáng ở nội thành",
        "cảnh sát đang tuần tra quanh khu vực hồ gươm",  
        "công an vừa kiểm tra giấy tờ các phương tiện trên đường láng",  
        "lực lượng cảnh sát giao thông đang điều tiết tại ngã tư cầu giấy",
        "xe đang chạy với tốc độ 60 km/h tại hà nội",
        "tốc độ xe khoảng 40 km/h trên quốc lộ 1a gần tp hồ chí minh",
        "ô tô di chuyển chậm 20 km/h quanh cầu chương dương hà nội",
        "xe tải đi với vận tốc 30 km/h tại đường trần hưng đạo tp hải phòng"
    ]
    
    for text in test_texts:
        result = NERTest(text)
        print(f"Text: {text}\nTotal result: {result}\n")