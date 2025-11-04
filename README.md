# Fashion-MM Dataset

## 🇺🇸 English | [🇷🇺 Русская версия](#русская-версия)

## Overview

Fashion-MM is a large-scale multimodal dataset for fashion analysis and understanding. It contains 8,496 high-quality fashion images with rich textual annotations.

## 🎯 Specialized for VK & All Cups Competitions

This dataset is specifically designed for **AI competitions** on platforms like **VK** and **All Cups**, featuring:

- **Multimodal challenges** combining computer vision and NLP
- **Real-world fashion scenarios** for practical AI applications
- **Comprehensive evaluation splits** for fair competition judging
- **Rich annotations** enabling diverse task formulations

## Key Features

- **Scale**: 8,496 fashion images (1.8 GB)
- **Diversity**: 8 fashion styles, 10+ garment types
- **Multimodal**: Detailed image-text pairs with comprehensive annotations
- **Research-ready**: Train/validation/test splits included
- **Competition-ready**: Perfect for hackathons and AI challenges

## Dataset Structure

```
Fashion-MM-Dataset-Final/
├── data/
│   ├── images/                 # All fashion images
│   └── annotations/
│       ├── fashion_mm_annotations.json      # Complete annotations
│       ├── fashion_mm_dataset.csv           # CSV metadata
│       ├── train_annotations.json           # Training split
│       ├── val_annotations.json             # Validation split
│       └── test_annotations.json            # Test split
├── docs/
│   └── DATASET_CARD.md         # Dataset documentation
├── examples/
│   └── load_dataset.py         # Example loading script
└── LICENSE                     # CC BY 4.0 license
```

## Quick Start

```python
import pandas as pd
import json
from PIL import Image
import os

# Load metadata
metadata = pd.read_csv('data/annotations/fashion_mm_dataset.csv')

# Load annotations
with open('data/annotations/fashion_mm_annotations.json', 'r') as f:
    annotations = json.load(f)

# Load an image
def load_image(image_id):
    image_path = f'data/images/{image_id}'
    return Image.open(image_path)

# Example usage
sample = metadata.iloc[0]
image = load_image(sample['image_id'])
print(f"Style: {sample['style']}")
print(f"Garment: {sample['garment_type']}")
```

## 🏆 Competition Tasks

### Primary Tasks for VK/All Cups:
1. **Fashion Style Classification** - Multi-class classification across 8 styles
2. **Multimodal Image Captioning** - Generate detailed descriptions from images
3. **Cross-Modal Retrieval** - Text-to-image and image-to-text search
4. **Style-Based Recommendation** - Personalized fashion suggestions
5. **Trend Analysis** - Identify dominant fashion trends

### Advanced Challenges:
- **Zero-shot classification** on unseen fashion combinations
- **Multi-label tagging** for complex fashion attributes
- **Style transfer** between different fashion categories
- **Price prediction** based on visual features

## Dataset Splits

The dataset includes carefully balanced splits for fair competition evaluation:

| Split | Images | Percentage | Purpose |
|-------|--------|------------|---------|
| Train | ~5,900 | 70% | Model training |
| Validation | ~1,270 | 15% | Hyperparameter tuning |
| Test | ~1,270 | 15% | Final evaluation |

## Evaluation Metrics

Suggested metrics for competition evaluation:
- **Classification**: Accuracy, F1-Score, Precision, Recall
- **Captioning**: BLEU, ROUGE, CIDEr, SPICE
- **Retrieval**: mAP@K, Recall@K, NDCG
- **Multimodal**: CLIPScore, Multi-modal Accuracy

## Citation

If you use this dataset in competitions or research, please cite:

```bibtex
@dataset{fashion_mm_2024,
  title = {Fashion-MM: Large-Scale Multimodal Fashion Dataset},
  author = {u5efu1 (Kondakov Vasiliy)},
  year = {2024},
  url = {https://github.com/u5sefu1/Fashion-MM-Dataset-Final}
}
```

## License

This dataset is licensed under Creative Commons Attribution 4.0 International.

---

# 🇷🇺 Русская версия

## Обзор

Fashion-MM — это крупномасштабный мультимодальный датасет для анализа и понимания моды. Содержит 8,496 высококачественных изображений модной одежды с богатыми текстовыми аннотациями.

## 🎯 Специализация для VK и All Cups

Этот датасет специально разработан для **AI-соревнований** на платформах **VK** и **All Cups** и включает:

- **Мультимодальные задачи**, сочетающие компьютерное зрение и NLP
- **Реалистичные сценарии моды** для практического применения ИИ
- **Сбалансированные разделения** для честного судейства соревнований
- **Богатые аннотации** для разнообразных формулировок задач

## Ключевые особенности

- **Объем**: 8,496 изображений моды (1.8 ГБ)
- **Разнообразие**: 8 стилей моды, 10+ типов одежды
- **Мультимодальность**: Пары изображение-текст с детальными аннотациями
- **Готовность к исследованиям**: Разделения на train/validation/test
- **Готовность к соревнованиям**: Идеален для хакатонов и AI-челленджей

## Структура датасета

```
Fashion-MM-Dataset-Final/
├── data/
│   ├── images/                 # Все изображения моды
│   └── annotations/
│       ├── fashion_mm_annotations.json      # Полные аннотации
│       ├── fashion_mm_dataset.csv           # CSV метаданные
│       ├── train_annotations.json           # Обучающая выборка
│       ├── val_annotations.json             # Валидационная выборка
│       └── test_annotations.json            # Тестовая выборка
├── docs/
│   └── DATASET_CARD.md         # Документация датасета
├── examples/
│   └── load_dataset.py         # Пример скрипта загрузки
└── LICENSE                     # Лицензия CC BY 4.0
```

## Быстрый старт

```python
import pandas as pd
import json
from PIL import Image
import os

# Загрузка метаданных
metadata = pd.read_csv('data/annotations/fashion_mm_dataset.csv')

# Загрузка аннотаций
with open('data/annotations/fashion_mm_annotations.json', 'r') as f:
    annotations = json.load(f)

# Загрузка изображения
def load_image(image_id):
    image_path = f'data/images/{image_id}'
    return Image.open(image_path)

# Пример использования
sample = metadata.iloc[0]
image = load_image(sample['image_id'])
print(f"Стиль: {sample['style']}")
print(f"Тип одежды: {sample['garment_type']}")
```

## 🏆 Задачи для соревнований

### Основные задачи для VK/All Cups:
1. **Классификация стилей моды** - Многоклассовая классификация по 8 стилям
2. **Мультимодальное описание изображений** - Генерация детальных описаний
3. **Кросс-модальный поиск** - Поиск по тексту и изображению
4. **Рекомендации по стилю** - Персонализированные модные предложения
5. **Анализ трендов** - Выявление доминирующих модных тенденций

### Продвинутые задачи:
- **Классификация zero-shot** на неизвестных комбинациях моды
- **Мульти-лейбл tagging** для сложных атрибутов моды
- **Перенос стиля** между разными категориями моды
- **Предсказание цены** на основе визуальных特征

## Разделения датасета

Датасет включает сбалансированные разделения для честной оценки:

| Выборка | Изображения | Процент | Назначение |
|---------|-------------|---------|------------|
| Train | ~5,900 | 70% | Обучение модели |
| Validation | ~1,270 | 15% | Настройка гиперпараметров |
| Test | ~1,270 | 15% | Финальная оценка |

## Метрики оценки

Рекомендуемые метрики для соревнований:
- **Классификация**: Accuracy, F1-Score, Precision, Recall
- **Описание**: BLEU, ROUGE, CIDEr, SPICE
- **Поиск**: mAP@K, Recall@K, NDCG
- **Мультимодальность**: CLIPScore, Multi-modal Accuracy

## Цитирование

Если используете датасет в соревнованиях или исследованиях, процитируйте:

```bibtex
@dataset{fashion_mm_2024,
  title = {Fashion-MM: Large-Scale Multimodal Fashion Dataset},
  author = {u5efu1 (Kondakov Vasiliy)},
  year = {2024},
  url = {https://github.com/u5sefu1/Fashion-MM-Dataset-Final}
}
```

## Лицензия

Данный датасет распространяется под лицензией Creative Commons Attribution 4.0 International.

---

<div align="center">

## 🚀 Идеально подходит для соревнований VK и All Cups!

**Создано специально для российского AI-сообщества** 🇷🇺

</div>
