
# YOLOv8 Model Evaluation Report

## 1. Project Overview
- Model: YOLOv8s
- Dataset: SULAND IID
- Task: Object detection
- Input image size: 640 × 640
- Classes: butterfly, starfish

## 2. Dataset Summary

| Split | Images | Butterfly | Starfish | Background |
|---|---:|---:|---:|---:|
| Train | 22756 | 3430 | 3281 | 16487 |
| Validation | 2836 | 431 | 373 | 2143 |
| Test | 3743 | 539 | 517 | 2737 |

- Missing image-label pairs: 0
- Invalid annotations: 0

## 3. Validation Results

| Metric | Score |
|---|---:|
| Precision | 0.8704 |
| Recall | 0.7258 |
| mAP@50 | 0.7052 |
| mAP@50–95 | 0.4521 |

## 4. Class-wise Results

| Class | Precision | Recall | mAP@50 |
|---|---:|---:|---:|
| Butterfly | 0.855 | 0.768 | 0.737 |
| Starfish | 0.885 | 0.684 | 0.673 |

## 5. Evaluation Notes
- Results are from the complete IID validation split.
- The reported metrics describe performance against the dataset annotations.
- These results do not establish real-world reliability or suitability for safety-critical decisions.

## 6. Conclusion
The YOLOv8 model was evaluated on 2,836 validation images. The evaluation records precision, recall, and mean Average Precision at IoU thresholds of 0.50 and 0.50–0.95.
