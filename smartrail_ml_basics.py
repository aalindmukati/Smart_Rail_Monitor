from pathlib import Path #! Handles file and directory paths
import argparse #! Instructions given to a program
import yaml #! Read Yaml file yaml (a human-readable data serialization standard commonly used for writing configuration files and transferring data between applications.)
import random 
import numpy as np
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image #! An image viewer 

sns.set_themes(style='darkgrid',context='notebook')

IMG_EXTS = {'.jpg','.jpeg','.png','.bmp','.webp'}

# LOADING DATASET CONFIG

def load_yaml(data_yaml):
    with open(data_yaml,'r',encoding='utf-8') as f:
        cfg = yaml.safe_load(f)

    names = cfg.get('names',{})

    if isinstance(names,list):
        names = {i:name for i,name in enumerate(names)}
    else:
        names = {int(k): v for k, v in names.items()}

    return cfg, names

def resolve_split_dir(cfg,yaml_path,split):
    value = cfg.get(split)

    if not value:
        return None
    
    p =Path(value)

    if not p.is_absolute():
        p = (Path(yaml_path).parent / p).resolve()

        return p