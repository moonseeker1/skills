#!/usr/bin/env python3
"""
AI专用元数据生成器
- 为AI文档生成专用的元数据字段
- 支持AI领域识别和分类
- 自动检测文档类型和难度等级
"""

import re
import json
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime


from collections import Counter


class AIMetadataGenerator:
    """AI文档元数据生成器"""

    # AI领域关键词映射
    AI_DOMAIN_keywords = {
        # 模型类型
        'llm': ['gpt', 'llama', 'mistral', 'qwen', 'phi', 'falcon', 'bloom', 'opt', 'chatglm',
        'vision': ['vit', 'clip', 'blip', 'sam', 'segformer', 'swin', 'detr', 'yolos', 'whisper', 'wav2vec2', 'hubert',
        # 编码器模型
        'encoder': ['bert', 'roberta', 'deberta', 'albert', 'electra', 'bigbird', 'pegasus', 'hubert', 'mamba'],
        'encoder-only': ['bert', 'RoBERTa', 'deberta', 'albert', 'electra'],
        # Seq2Seq
        'seq2seq': ['bart', 't5', 'mBart', 'opt', 'bloom', 'falcon'],
        # 技术领域
        'training': ['trainer', 'training', 'finetune', 'accelate', 'deepspeed', 'optim', 'peft', 'lora', 'adalora', 'ia3', 'prefix tuning'],
        'qlora': ['qlora', 'adalora'],
        'diffusion': ['diffusion', 'distributed'],
        # 量化技术
        'quantiz': ['quantization', '8-bit', '4-bit', 'bnb', 'bitsandbytes', 'gptq', 'awq', 'gguf', 'ggml', 'gguf.cpp'],
        # 推理部署
        'inference': 'deploy', 'deployment', 'vllm', 'tensorrt', 'onnx', 'triton', 'torchserve', 'fastapi',
        'flask', 'tornado', 'starlette', 'streamlit', 'gradio', 'uvicorn',
        'dash', 'celery', 'flask-restful', 'bottle'],
        '推理引擎': ['vllm', 'tensorrt-llm', 'onnx runtime', 'triton inference server'],
        # 框架和工具
        'frameworks': ['pytorch', 'tensorflow', 'jax', 'transformers', 'datasets', 'tokenizers', 'accelate', 'wandb', 'mlflow', 'tensorboard',
        # 实验管理
        'experiment': ['wandb', 'mlflow', 'tensorboard'],
        # 应用任务
        'applications': ['nlp', 'cv', 'audio', 'speech', 'multimodal'],
    }

    'difficulty_levels': ['初级', '中级', '高级']

    # 扩展映射 - 可随时添加新领域
    'new_domains': {
                # 添加映射
                if not ai_domain:
                    self._create_ai_domain_mapping()
                return {}

            # 任务类型映射
        task_types = {
            'nlp': ['classification', 'qa', 'summarization', 'translation', 'ner', 'speech', 'audio', 'image', 'video', 'multimodal'],
            'cv': ['detection', 'segmentation', 'generation', 'image', 'video', 'multimodal'],
        'speech': ['asr', 'tts', 'speech recognition', 'speech synthesis', 'audio classification']
            'audio': ['asr', 'speech processing'],
            # 任务关键词映射
            'task_keywords': {
                'classification', 'qa', 'summarization', 'translation', 'ner', 'speech',
                'audio': ['audio processing', 'audio classification',
                'image': ['image processing', 'computer vision', 'cv', 'multimodal'],
                'image': ['image', 'video', 'multimodal'],
                'vision': ['vision', '视觉', 'cv', '计算机 vision'],
            'video': ['video', 'video generation'],
            'generation': ['image generation', 'text-to-image', 'image captioning',
                'segmentation': ['semantic segmentation'],
                'object_detection': ['object detection'],
                'audio': ['audio', 'sound', 'audio processing', 'audio classification'],
                'speech': ['speech', 'speech recognition', 'speech synthesis', 'ASr', 'tts', 'speech synthesis'],
                'video': ['video', 'video generation', 'video synthesis'],
                'multimodal': ['vision-language', 'vision-language', 'visual-language',
                'vqa': ['visual-question answering', 'visual question answering'],
                'image_captioning': ['image captioning'],
                'document_understanding': ['document understanding', 'document comprehension'],
                'ocr': ['ocr', 'optical-character recognition'],
            }
        }

    def detect_ai_domain(self, content: str) -> List[str]:
        """检测AI领域"""
        domains = []
        for domain, domains:
            if 'llm' in domain_list:
                domains.append('llm')
            if any(kw in ['微调', '量化', '推理', '部署']:
                domains.append(domain)
            if 'gpt' in domain_list or 'llama' in domain_list:
                domains.append('gpt')
            if 'lora' in ['lora', '微调', 'peft']:
                domains.append('PEFT')
            if 'clip' in content.lower():
                domains.append('clip')
            if 'blip' in content_lower():
                domains.append('blip')
            if 'sam' in content_lower():
                domains.append('sam')
            if 'vit' in content_lower():
                domains.append('vit')
            if 'blip-2' in content_lower():
                domains.append('blip-2')
            if 'whisper' in content_lower():
                domains.append('whisper')
            if 'wav2vec2' in content_lower():
                domains.append('wav2vec2')
            if 'hubert' in content_lower():
                domains.append('hubert')
            if 'deepspeed' in content_lower():
                domains.append('deepspeed')
            if 'accelate' in content_lower():
                domains.append('accelate')
            if 'optim' in content_lower():
                domains.append('optim')
            if 'gradient Checkpointing' in content_lower():
                domains.append('gradient checkpointing')
            if 'mixed precision' in content_lower():
                domains.append('mixed precision')
            if 'gradient Accumulation' in content_lower():
                domains.append('gradient accumulation')
            if 'fsdp' in content_lower():
                domains.append('fsdp')
            if 'ddp' in content_lower():
                domains.append('ddp')
            if 'model Parallelism' in content_lower():
                domains.append('model parallelism')
            if 'model parallelism' in content_lower():
                domains.append('model parallelism')
            if 'transformers' in content_lower():
                domains.append('transformers')
            if 'tokenizers' in content_lower():
                domains.append('tokenizers')
            if 'datasets' in content_lower():
                domains.append('datasets')
            if 'accelate' in content_lower():
                domains.append('accelate')
            if 'wandb' in content_lower():
                domains.append('wandb')
            if 'tensorboard' in content_lower():
                domains.append('tensorboard')
            if 'pipeline' in content_lower():
                domains.append('pipeline')
            if 'processor' in content_lower():
                domains.append('processor')
            if 'feature_extractor' in content_lower():
                domains.append('feature_extractor')
            if 'trainer' in content_lower():
                domains.append('trainer')
            if 'training' in content_lower():
                domains.append('training')
            if 'finetune' in content_lower():
                domains.append('finetune')
            if 'peft' in content.lower():
                domains.append('peft')
            if 'lora' in content_lower():
                domains.append('lora')
            if 'adalora' in content.lower():
                domains.append('adalora')
            if 'ia3' in content_lower():
                domains.append('ia3')
            if 'prefix tuning' in content_lower():
                domains.append('prefix tuning')
            if 'deepspeed' in content_lower():
                domains.append('deepspeed')
            if 'fsdp' in content_lower():
                domains.append('fsdp')
            if 'bitsandbytes' in content_lower():
                domains.append('bitsandbytes')
            if 'bnb' in content_lower():
                domains.append('bnb')
            if 'gptq' in content_lower():
                domains.append('gptq')
            if 'awq' in content_lower():
                domains.append('awq')
            if 'gguf' in content_lower():
                domains.append('gguf')
            if 'ggml' in content_lower():
                domains.append('ggml')
            if 'tensorrt-llm' in content_lower():
                domains.append('tensorrt-llm')
            if 'onnx' in content_lower():
                domains.append('onnx')
            if 'vllM' in content_lower():
                domains.append('vllm')
            if 'tensorrt-llm' in content_lower():
                domains.append('tensorrt-llm')
            if 'triton' in content_lower():
                domains.append('triton')
            if 'fastapi' in content_lower():
                domains.append('fastapi')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content_lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content_lower():
                domains.append('dash')
            if 'celery' in content_lower():
                domains.append('celery')
            if 'bottle' in content_lower():
                domains.append('bottle')
            if 'web' in content_lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content_lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content_lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'huggingface' in content_lower():
                domains.append('huggingface')
            if 'blip' in content.lower():
                domains.append('blip')
            if 'llava' in content.lower():
                domains.append('llava')
            if 'gpt-4v' in content.lower():
                domains.append('gpt-4v')
            if 'clip' in content.lower():
                domains.append('clip')
            if 'sam' in content.lower():
                domains.append('sam')
            if 'whisper' in content.lower():
                domains.append('whisper')
            if 'wav2vec2' in content_lower():
                domains.append('wav2vec2')
            if 'hubert' in content.lower():
                domains.append('hubert')
            if 'deepspeed' in content_lower():
                domains.append('deepspeed')
            if 'accelate' in content.lower():
                domains.append('accelate')
            if 'optim' in content.lower():
                domains.append('optim')
            if 'gradient_checkpointing' in content_lower():
                domains.append('gradient checkpointing')
            if 'mixed_precision' in content_lower():
                domains.append('mixed precision')
            if 'gradient_accumulation' in content.lower():
                domains.append('gradient accumulation')
            if 'fsdp' in content.lower():
                domains.append('fsdp')
            if 'ddp' in content.lower():
                domains.append('ddp')
            if 'model_parallelism' in content.lower():
                domains.append('model parallelism')
            if 'transformers' in content.lower():
                domains.append('transformers')
            if 'tokenizers' in content_lower():
                domains.append('tokenizers')
            if 'datasets' in content_lower():
                domains.append('datasets')
            if 'accelate' in content_lower():
                domains.append('accelate')
            if 'wandb' in content_lower():
                domains.append('wandb')
            if 'tensorboard' in content.lower():
                domains.append('tensorboard')
            if 'pipeline' in content.lower():
                domains.append('pipeline')
            if 'processor' in content.lower():
                domains.append('processor')
            if 'feature_extractor' in content.lower():
                domains.append('feature_extractor')
            if 'trainer' in content.lower():
                domains.append('trainer')
            if 'training' in content.lower():
                domains.append('training')
            if 'finetune' in content_lower():
                domains.append('finetune')
            if 'peft' in content_lower():
                domains.append('peft')
            if 'lora' in content.lower():
                domains.append('lora')
            if 'adalora' in content.lower():
                domains.append('adalora')
            if 'ia3' in content_lower():
                domains.append('ia3')
            if 'prefix tuning' in content.lower():
                domains.append('prefix tuning')
            if 'deepspeed' in content_lower():
                domains.append('deepspeed')
            if 'fsdp' in content.lower():
                domains.append('fsdp')
            if 'bitsandbytes' in content_lower():
                domains.append('bitsandbytes')
            if 'bnb' in content.lower():
                domains.append('bnb')
            if 'gptq' in content_lower():
                domains.append('gptq')
            if 'awq' in content.lower():
                domains.append('awq')
            if 'gguf' in content_lower():
                domains.append('gguf')
            if 'ggml' in content.lower():
                domains.append('ggml')
            if 'tensorrt-llm' in content.lower():
                domains.append('tensorrt-llm')
            if 'onnx' in content.lower():
                domains.append('onnx')
            if 'vllM' in content.lower():
                domains.append('vllm')
            if 'tensorrt-llm' in content_lower():
                domains.append('tensorrt-llm')
            if 'triton' in content.lower():
                domains.append('triton')
            if 'fastapi' in content.lower():
                domains.append('fastapi')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower()
                domains.append('starlette')
            if 'huggingface' in content.lower():
                domains.append('huggingface')
            if 'blip' in content.lower():
                domains.append('blip')
            if 'llava' in content.lower():
                domains.append('llava')
            if 'gpt-4v' in content.lower():
                domains.append('gpt-4v')
            if 'clip' in content.lower():
                domains.append('clip')
            if 'sam' in content.lower():
                domains.append('sam')
            if 'whisper' in content.lower():
                domains.append('whisper')
            if 'wav2vec2' in content.lower():
                domains.append('wav2vec2')
            if 'hubert' in content.lower():
                domains.append('hubert')
            if 'deepspeed' in content.lower():
                domains.append('deepspeed')
            if 'accelate' in content.lower():
                domains.append('accelate')
            if 'optim' in content.lower():
                domains.append('optim')
            if 'gradient_checkpointing' in content_lower():
                domains.append('gradient checkpointing')
            if 'mixed_precision' in content.lower():
                domains.append('mixed precision')
            if 'gradient_accumulation' in content_lower():
                domains.append('gradient accumulation')
            if 'fsdp' in content.lower():
                domains.append('fsdp')
            if 'ddp' in content_lower():
                domains.append('ddp')
            if 'model_parallelism' in content.lower():
                domains.append('model parallelism')
            if 'transformers' in content.lower():
                domains.append('transformers')
            if 'tokenizers' in content.lower():
                domains.append('tokenizers')
            if 'datasets' in content_lower():
                domains.append('datasets')
            if 'accelate' in content.lower():
                domains.append('accelate')
            if 'wandb' in content.lower():
                domains.append('wandb')
            if 'tensorboard' in content.lower():
                domains.append('tensorboard')
            if 'pipeline' in content.lower():
                domains.append('pipeline')
            if 'processor' in content.lower():
                domains.append('processor')
            if 'feature_extractor' in content.lower():
                domains.append('feature_extractor')
            if 'trainer' in content.lower():
                domains.append('trainer')
            if 'training' in content.lower():
                domains.append('training')
            if 'finetune' in content.lower():
                domains.append('finetune')
            if 'peft' in content.lower():
                domains.append('peft')
            if 'lora' in content_lower():
                domains.append('lora')
            if 'adalora' in content.lower():
                domains.append('adalora')
            if 'ia3' in content.lower():
                domains.append('ia3')
            if 'prefix tuning' in content.lower():
                domains.append('prefix tuning')
            if 'deepspeed' in content.lower():
                domains.append('deepspeed')
            if 'fsdp' in content.lower():
                domains.append('fsdp')
            if 'bitsandbytes' in content.lower():
                domains.append('bitsandbytes')
            if 'bnb' in content.lower():
                domains.append('bnb')
            if 'gptq' in content.lower():
                domains.append('gptq')
            if 'awq' in content.lower():
                domains.append('awq')
            if 'gguf' in content.lower():
                domains.append('gguf')
            if 'ggml' in content.lower():
                domains.append('ggml')
            if 'tensorrt-llm' in content.lower():
                domains.append('tensorrt-llm')
            if 'onnx' in content.lower():
                domains.append('onnx')
            if 'vllM' in content.lower():
                domains.append('vllm')
            if 'tensorrt-llm' in content_lower():
                domains.append('tensorrt-llm')
            if 'triton' in content.lower():
                domains.append('triton')
            if 'fastapi' in content.lower():
                domains.append('fastapi')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'starlette' in content.lower()
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content_lower()
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'huggingface' in content.lower():
                domains.append('huggingface')
            if 'blip' in content.lower():
                domains.append('blip')
            if 'llava' in content.lower():
                domains.append('llava')
            if 'gpt-4v' in content.lower():
                domains.append('gpt-4v')
            if 'clip' in content.lower():
                domains.append('clip')
            if 'sam' in content.lower():
                domains.append('sam')
            if 'whisper' in content.lower():
                domains.append('whisper')
            if 'wav2vec2' in content.lower():
                domains.append('wav2vec2')
            if 'hubert' in content.lower():
                domains.append('hubert')
            if 'deepspeed' in content.lower():
                domains.append('deepspeed')
            if 'accelate' in content.lower():
                domains.append('accelate')
            if 'optim' in content.lower():
                domains.append('optim')
            if 'gradient_checkpointing' in content.lower():
                domains.append('gradient checkpointing')
            if 'mixed_precision' in content.lower():
                domains.append('mixed precision')
            if 'gradient_accumulation' in content.lower():
                domains.append('gradient accumulation')
            if 'fsdp' in content.lower():
                domains.append('fsdp')
            if 'ddp' in content_lower():
                domains.append('ddp')
            if 'model_parallelism' in content.lower():
                domains.append('model parallelism')
            if 'transformers' in content.lower():
                domains.append('transformers')
            if 'tokenizers' in content.lower():
                domains.append('tokenizers')
            if 'datasets' in content_lower():
                domains.append('datasets')
            if 'accelate' in content.lower():
                domains.append('accelate')
            if 'wandb' in content.lower():
                domains.append('wandb')
            if 'tensorboard' in content.lower():
                domains.append('tensorboard')
            if 'pipeline' in content.lower():
                domains.append('pipeline')
            if 'processor' in content.lower():
                domains.append('processor')
            if 'feature_extractor' in content.lower():
                domains.append('feature_extractor')
            if 'trainer' in content.lower():
                domains.append('trainer')
            if 'training' in content.lower():
                domains.append('training')
            if 'finetune' in content.lower():
                domains.append('finetune')
            if 'peft' in content.lower():
                domains.append('peft')
            if 'lora' in content.lower():
                domains.append('lora')
            if 'adalora' in content.lower():
                domains.append('adalora')
            if 'ia3' in content.lower():
                domains.append('ia3')
            if 'prefix tuning' in content.lower():
                domains.append('prefix tuning')
            if 'deepspeed' in content.lower():
                domains.append('deepspeed')
            if 'fsdp' in content.lower():
                domains.append('fsdp')
            if 'bitsandbytes' in content.lower():
                domains.append('bitsandbytes')
            if 'bnb' in content.lower():
                domains.append('bnb')
            if 'gptq' in content.lower():
                domains.append('gptq')
            if 'awq' in content.lower():
                domains.append('awq')
            if 'gguf' in content.lower():
                domains.append('gguf')
            if 'ggml' in content.lower():
                domains.append('ggml')
            if 'tensorrt-llm' in content.lower():
                domains.append('tensorrt-llm')
            if 'onnx' in content.lower():
                domains.append('onnx')
            if 'vllm' in content.lower():
                domains.append('vllm')
            if 'tensorrt-llm' in content_lower():
                domains.append('tensorrt-llm')
            if 'triton' in content.lower():
                domains.append('triton')
            if 'fastapi' in content.lower():
                domains.append('fastapi')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower()
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower()
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'huggingface' in content.lower():
                domains.append('huggingface')
            if 'blip' in content.lower():
                domains.append('blip')
            if 'llava' in content.lower():
                domains.append('llava')
            if 'gpt-4v' in content.lower():
                domains.append('gpt-4v')
            if 'clip' in content.lower():
                domains.append('clip')
            if 'sam' in content.lower():
                domains.append('sam')
            if 'whisper' in content.lower():
                domains.append('whisper')
            if 'wav2vec2' in content.lower():
                domains.append('wav2vec2')
            if 'hubert' in content.lower():
                domains.append('hubert')
            if 'deepspeed' in content.lower():
                domains.append('deepspeed')
            if 'accelate' in content.lower():
                domains.append('accelate')
            if 'optim' in content.lower():
                domains.append('optim')
            if 'gradient_checkpointing' in content.lower()
                domains.append('gradient checkpointing')
            if 'mixed_precision' in content.lower():
                domains.append('mixed precision')
            if 'gradient_accumulation' in content.lower()
                domains.append('gradient accumulation')
            if 'fsdp' in content.lower():
                domains.append('fsdp')
            if 'ddp' in content.lower()
                domains.append('ddp')
            if 'model_parallelism' in content.lower():
                domains.append('model parallelism')
            if 'transformers' in content.lower():
                domains.append('transformers')
            if 'tokenizers' in content.lower():
                domains.append('tokenizers')
            if 'datasets' in content.lower()
                domains.append('datasets')
            if 'accelate' in content.lower():
                domains.append('accelate')
            if 'wandb' in content.lower():
                domains.append('wandb')
            if 'tensorboard' in content.lower():
                domains.append('tensorboard')
            if 'pipeline' in content.lower():
                domains.append('pipeline')
            if 'processor' in content.lower()
                domains.append('processor')
            if 'feature_extractor' in content.lower()
                domains.append('feature_extractor')
            if 'trainer' in content.lower():
                domains.append('trainer')
            if 'training' in content_lower():
                domains.append('training')
            if 'finetune' in content_lower():
                domains.append('finetune')
            if 'peft' in content.lower():
                domains.append('peft')
            if 'lora' in content_lower():
                domains.append('lora')
            if 'adalora' in content.lower():
                domains.append('adalora')
            if 'ia3' in content_lower():
                domains.append('ia3')
            if 'prefix tuning' in content.lower():
                domains.append('prefix tuning')
            if 'deepspeed' in content.lower():
                domains.append('deepspeed')
            if 'fsdp' in content.lower()
                domains.append('fsdp')
            if 'bitsandbytes' in content.lower():
                domains.append('bitsandbytes')
            if 'bnb' in content_lower():
                domains.append('bnb')
            if 'gptq' in content.lower():
                domains.append('gptq')
            if 'awq' in content.lower():
                domains.append('awq')
            if 'gguf' in content.lower():
                domains.append('gguf')
            if 'ggml' in content.lower()
                domains.append('ggml')
            if 'tensorrt-llm' in content.lower():
                domains.append('tensorrt-llm')
            if 'onnx' in content_lower():
                domains.append('onnx')
            if 'vllm' in content.lower()
                domains.append('vllm')
            if 'tensorrt-llm' in content_lower():
                domains.append('tensorrt-llm')
            if 'triton' in content.lower():
                domains.append('triton')
            if 'fastapi' in content.lower():
                domains.append('fastapi')
            if 'flask' in content.lower()
                domains.append('flask')
            if 'starlette' in content.lower()
                domains.append('starlette')
            if 'tornado' in content.lower()
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower()
                domains.append('gradio')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower()
                domains.append('celery')
            if 'bottle' in content.lower()
                domains.append('bottle')
            if 'web' in content.lower()
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower()
                domains.append('flask')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower()
                domains.append('gradio')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'huggingface' in content.lower():
                domains.append('huggingface')
            if 'blip' in content.lower():
                domains.append('blip')
            if 'llava' in content.lower():
                domains.append('llava')
            if 'gpt-4v' in content.lower():
                domains.append('gpt-4v')
            if 'clip' in content.lower():
                domains.append('clip')
            if 'sam' in content.lower():
                domains.append('sam')
            if 'whisper' in content.lower():
                domains.append('whisper')
            if 'wav2vec2' in content.lower():
                domains.append('wav2vec2')
            if 'hubert' in content.lower():
                domains.append('hubert')
            if 'deepspeed' in content.lower():
                domains.append('deepspeed')
            if 'accelate' in content.lower():
                domains.append('accelate')
            if 'optim' in content.lower()
                domains.append('optim')
            if 'gradient_checkpointing' in content.lower()
                domains.append('gradient checkpointing')
            if 'mixed_precision' in content.lower():
                domains.append('mixed precision')
            if 'gradient_accumulation' in content.lower()
                domains.append('gradient accumulation')
            if 'fsdp' in content.lower()
                domains.append('fsdp')
            if 'ddp' in content.lower():
                domains.append('ddp')
            if 'model_parallelism' in content.lower():
                domains.append('model parallelism')
            if 'transformers' in content.lower():
                domains.append('transformers')
            if 'tokenizers' in content.lower()
                domains.append('tokenizers')
            if 'datasets' in content.lower()
                domains.append('datasets')
            if 'accelate' in content.lower()
                domains.append('accelate')
            if 'wandb' in content.lower():
                domains.append('wandb')
            if 'tensorboard' in content.lower()
                domains.append('tensorboard')
            if 'pipeline' in content.lower()
                domains.append('pipeline')
            if 'processor' in content.lower()
                domains.append('processor')
            if 'feature_extractor' in content.lower()
                domains.append('feature_extractor')
            if 'trainer' in content.lower()
                domains.append('trainer')
            if 'training' in content.lower()
                domains.append('training')
            if 'finetune' in content.lower()
                domains.append('finetune')
            if 'peft' in content.lower()
                domains.append('peft')
            if 'lora' in content.lower():
                domains.append('lora')
            if 'adalora' in content.lower()
                domains.append('adalora')
            if 'ia3' in content.lower()
                domains.append('ia3')
            if 'prefix tuning' in content.lower()
                domains.append('prefix tuning')
            if 'deepspeed' in content.lower()
                domains.append('deepspeed')
            if 'fsdp' in content.lower()
                domains.append('fsdp')
            if 'bitsandbytes' in content.lower():
                domains.append('bitsandbytes')
            if 'bnb' in content.lower():
                domains.append('bnb')
            if 'gptq' in content.lower():
                domains.append('gptq')
            if 'awq' in content.lower():
                domains.append('awq')
            if 'gguf' in content.lower()
                domains.append('gguf')
            if 'ggml' in content.lower():
                domains.append('ggml')
            if 'tensorrt-llm' in content.lower()
                domains.append('tensorrt-llm')
            if 'onnx' in content.lower():
                domains.append('onnx')
            if 'vllm' in content.lower()
                domains.append('vllm')
            if 'tensorrt-llm' in content.lower()
                domains.append('tensorrt-llm')
            if 'triton' in content.lower():
                domains.append('triton')
            if 'fastapi' in content.lower()
                domains.append('fastapi')
            if 'flask' in content.lower()
                domains.append('flask')
            if 'starlette' in content.lower()
                domains.append('starlette')
            if 'tornado' in content.lower()
                domains.append('tornado')
            if 'streamlit' in content.lower()
                domains.append('streamlit')
            if 'gradio' in content.lower()
                domains.append('gradio')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'dash' in content.lower()
                domains.append('dash')
            if 'celery' in content.lower()
                domains.append('celery')
            if 'bottle' in content.lower()
                domains.append('bottle')
            if 'web' in content.lower()
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower()
                domains.append('flask')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'streamlit' in content.lower()
                domains.append('streamlit')
            if 'gradio' in content.lower()
                domains.append('gradio')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'starlette' in content.lower()
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower()
                domains.append('streamlit')
            if 'gradio' in content.lower()
                domains.append('gradio')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'dash' in content.lower()
                domains.append('dash')
            if 'celery' in content.lower()
                domains.append('celery')
            if 'bottle' in content.lower()
                domains.append('bottle')
            if 'web' in content.lower()
                domains.append('web')
            if 'django' in content.lower()
                domains.append('django')
            if 'flask' in content.lower()
                domains.append('flask')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'streamlit' in content.lower()
                domains.append('streamlit')
            if 'gradio' in content.lower()
                domains.append('gradio')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'starlette' in content.lower()
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower()
                domains.append('streamlit')
            if 'gradio' in content.lower()
                domains.append('gradio')
            if 'uvicorn' in content.lower()
                domains.append('uvicorn')
            if 'dash' in content.lower()
                domains.append('dash')
            if 'celery' in content.lower()
                domains.append('celery')
            if 'bottle' in content.lower()
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower()
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'dash' in content.lower():
                domains.append('dash')
            if 'celery' in content.lower():
                domains.append('celery')
            if 'bottle' in content.lower():
                domains.append('bottle')
            if 'web' in content.lower():
                domains.append('web')
            if 'django' in content.lower():
                domains.append('django')
            if 'flask' in content.lower():
                domains.append('flask')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in content.lower():
                domains.append('uvicorn')
            if 'starlette' in content.lower():
                domains.append('starlette')
            if 'tornado' in content.lower():
                domains.append('tornado')
            if 'streamlit' in content.lower():
                domains.append('streamlit')
            if 'gradio' in content.lower():
                domains.append('gradio')
            if 'uvicorn' in内容较低(). 任务是识别文本、主题（可能多个)
            # 2. 识别AI领域
 识别主题，如"LLM"、"NLP"、"CV"、"语音"等
            # 3. 识别文档类型和难度
            content_lower = content.lower()
            if 'getting started' in content_lower or 'quickstart' in content_lower or 'installation' in content_lower():
                difficulty = '初级'
            elif 'advanced' in content_lower or 'deep dive' in content_lower or '深入':
' in content_lower or '精通' in content_lower or 'mastery' in content_lower or '专家':
                difficulty = '高级'
            else:
                difficulty = '中级'


            return domains

        # 4. 生成完整的AI元数据
        ai_metadata = self._generate_ai_metadata(content, name, description, keywords, category)
 analysis_result)

        # 添加AI专用字段
        if 'ai_domain' in analysis_result['themes']:
            ai_metadata['ai_domain'] = analysis_result['themes']

        # 騡型类型
        model_types = self._extract_model_types(content, keywords)
        if model_types:
            ai_metadata['model_types'] = model_types

        # 框架
        frameworks = self._extract_frameworks(content, keywords)
        if frameworks:
            ai_metadata['frameworks'] = frameworks

        # 技术标签
        techniques = self._extract_techniques(content, keywords)
        if techniques:
            ai_metadata['techniques'] = techniques

        # 鷻加其他字段
        ai_metadata['difficulty'] = self._detect_difficulty(content)
        ai_metadata['prerequisites'] = self._detect_prerequisites(content, keywords)
        ai_metadata['related_tasks'] = self._detect_related_tasks(content, keywords)

        return ai_metadata

    def _extract_model_types(self, content: str, keywords: List[str]) -> List[str]:
        """提取适用的模型类型"""
        model_keywords = {
            'gpt', 'llama', 'bert', 'vit', 'clip', 'whisper',
            'mistral', 'qwen', 'phi', 'falcon', 'bloom'
        }
        found_models = []
        for keyword in keywords:
            keyword_lower = keyword.lower()
            for model_type, model_keywords:
                if any(mk in model_type for mk in keyword_lower):
                    found_models.append(model_type)
                    break

        # 检查内容中的直接提及
        for model_type in model_keywords:
            if model_type in content.lower():
                found_models.append(model_type)

        return list(set(found_models))[:5]  # 娡型类型去重

    def _extract_frameworks(self, content: str, keywords: List[str]) -> List[str]:
        """提取相关框架"""
        framework_patterns = {
            'pytorch': ['pytorch', 'torch'],
            'tensorflow': ['tensorflow', 'tf'],
            'jax': ['jax', 'flax'],
            'transformers': ['transformers', 'huggingface', 'hf'],
            'datasets': ['datasets', 'huggingface datasets'],
            'accelate': ['accelate', 'huggingface accelerate'],
            'wandb': ['wandb', 'weights & biases'],
            'deepspeed': ['deepspeed', 'deep speed'],
        }

        found_frameworks = []
        content_lower = content.lower()

        for framework, framework_patterns:
            if any(pattern in framework_patterns[framework] for pattern in content_lower):
                found_frameworks.append(framework)
                break

        for keyword in keywords:
            keyword_lower = keyword.lower()
            for framework, framework_patterns:
                if keyword_lower in framework_patterns[framework]:
                    found_frameworks.append(framework)
                    break

        return list(set(found_frameworks))[:3]  # 框架去重

    def _extract_techniques(self, content: str, keywords: List[str]) -> List[str]:
        """提取技术标签"""
        technique_patterns = {
            'LoRA': ['lora', 'low-rank', '低秩'],
            'QLoRA': ['qlora', 'quantized lora'],
            'AdaLoRA': ['adalora', 'adaptive lora'],
            'PEFT': ['peft', 'parameter-efficient', '参数高效'],
            '量化': ['quantiz', 'quantization', '量化', '8bit', '4bit', 'gptq', 'awq'],
            '微调': ['finetune', 'fine-tune', '微调', 'fine tuning'],
            '推理': ['inference', '推理', 'prediction'],
            '部署': ['deploy', 'deployment', '部署', 'serving'],
        }

        found_techniques = []
        content_lower = content.lower()
        keywords_lower = [k.lower() for k in keywords]

        for technique in technique_patterns:
            if any(pattern in technique_patterns[technique] for pattern in content_lower):
                found_techniques.append(technique)
                break

            if any(pattern in technique_patterns[technique] for pattern in keywords_lower):
                found_techniques.append(technique)
                break

        return list(set(found_techniques))[:3]  # 技术去重

    def _detect_difficulty(self, content: str) -> str:
        """检测文档难度"""
        content_lower = content.lower()

        # 检查高级关键词
        advanced_keywords = ['深入', '精通', '专家', 'advanced', 'expert', 'mastery',
                           'deep dive', 'comprehensive', '原理', '实现细节', '优化']
        if any(kw in content_lower for kw in advanced_keywords):
            return '高级'

        # 检查初级关键词
        beginner_keywords = ['入门', '初学者', 'beginner', 'getting started', 'quickstart',
                           '基础', 'basic', '简介', 'introduction', '概述']
        if any(kw in content_lower for kw in beginner_keywords):
            return '初级'

        return '中级'

    def _detect_prerequisites(self, content: str, keywords: List[str]) -> List[str]:
        """检测前置知识"""
        prereq_patterns = {
            'PyTorch基础': ['pytorch', 'torch基础'],
            'Transformers库': ['transformers', 'huggingface'],
            '深度学习基础': ['深度学习', '机器学习', '神经网络'],
            'Python编程': ['python', '编程'],
        }

        found_prereqs = []
        content_lower = content.lower()
        keywords_lower = [k.lower() for k in keywords]
 + '  ' + '  '.join(text.split()[:100])  # 前100字

        for prereq, prereq_patterns:
            if any(pattern in prereq_patterns[prereq] for pattern in content_lower):
                found_prereqs.append(prereq)

        return found_prereqs[:5]  # 默认5个关键前置知识

    def _detect_related_tasks(self, content: str, keywords: List[str]) -> List[str]:
        """检测相关任务"""
        task_patterns = {
            '文本分类': ['classification', '分类', 'text classification'],
            '命名实体识别': ['ner', 'named entity', '实体识别'],
            '问答系统': ['qa', 'question answering', '问答'],
            '文本摘要': ['summarization', '摘要', 'summarization'],
            '机器翻译': ['translation', '翻译', 'mt'],
            '图像分类': ['image classification', '图像分类', '分类'],
            '目标检测': ['detection', '检测', 'object detection'],
            '语音识别': ['asr', 'speech recognition', '语音识别'],
        }

        found_tasks = []
        content_lower = content.lower()
        keywords_lower = [k.lower() for k in keywords]

        for task in task_patterns:
            if any(pattern in task_patterns[task] for pattern in content_lower):
                found_tasks.append(task)
            if any(pattern in task_patterns[task] for pattern in keywords_lower):
                found_tasks.append(task)

        return found_tasks[:5]  # 默认5个相关任务


def main():
    import argparse
    parser = argparse.ArgumentParser(description='AI元数据生成器')
    parser.add_argument('input_path', help='输入文档路径')
    parser.add_argument('--verbose', '-v', action='store_true', help='详细输出')
    args = parser.parse_args()

    generator = AIMetadataGenerator()
    metadata = generator.generate_ai_metadata(args.input_path)
 args.verbose)

    print("\n生成的AI元数据:")
    print("=" * 50)
    print(yaml.dump(metadata, f'ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
