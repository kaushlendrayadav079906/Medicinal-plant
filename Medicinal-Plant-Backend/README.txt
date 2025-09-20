1) Prepare dataset: create data/train/{class}/ and data/val/{class}/ with images.
2) Edit labels.csv with class metadata (class_name,scientificName,localName,medicinalFeature)
3) Create virtualenv and install requirements.txt
4) Run: python make_classes.py
5) Train: python train.py --data-dir data --epochs 10
6) Serve: python serve.py --model models/plant_model.h5 --port 5000
