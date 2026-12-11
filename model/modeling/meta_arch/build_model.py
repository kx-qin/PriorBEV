import pdb
import torch

from detectron2.utils.logger import _log_api_usage
from detectron2.modeling.meta_arch import META_ARCH_REGISTRY

def build_model(cfg,):
    meta_arch = cfg.MODEL.META_ARCHITECTURE
    model = META_ARCH_REGISTRY.get(meta_arch)(cfg)
    model.to(torch.device(cfg.MODEL.DEVICE))
    _log_api_usage("modeling.meta_arch." + meta_arch)
    return model

