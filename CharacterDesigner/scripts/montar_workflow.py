#!/usr/bin/env python3
"""Monta um workflow ComfyUI (formato API) para Anima, SDXL ou SD1.5, com LoRAs opcionais."""
import argparse, json

PADRAO = {  # largura, altura, steps, cfg, sampler, scheduler
    "anima": (896, 1152, 35, 4.5, "er_sde", "simple"),
    "sdxl": (832, 1216, 28, 6.0, "euler_ancestral", "normal"),
    "sd15": (512, 768, 28, 7.0, "dpmpp_2m", "karras"),
}

def node(cls, **inputs):
    return {"class_type": cls, "inputs": inputs}

def montar(a):
    w, h, steps, cfg, sampler, sched = PADRAO[a.familia]
    g = {}
    if a.familia == "anima":
        g["1"] = node("UNETLoader", unet_name=a.modelo, weight_dtype="default")
        g["2"] = node("CLIPLoader", clip_name=a.text_encoder, type="stable_diffusion")
        g["3"] = node("VAELoader", vae_name=a.vae)
        model, clip, vae = ["1", 0], ["2", 0], ["3", 0]
    else:
        g["1"] = node("CheckpointLoaderSimple", ckpt_name=a.modelo)
        model, clip, vae = ["1", 0], ["1", 1], ["1", 2]
    for i, item in enumerate(a.lora or []):
        nome, sep, peso = item.rpartition(":")
        if not sep:
            nome, peso = item, "0.7"
        if not nome.endswith(".safetensors"):
            raise SystemExit(f"LoRA precisa ser .safetensors: {nome}")
        k = str(100 + i)
        if a.familia == "anima":
            g[k] = node("LoraLoaderModelOnly", model=model, lora_name=nome, strength_model=float(peso))
            model = [k, 0]
        else:
            g[k] = node("LoraLoader", model=model, clip=clip, lora_name=nome,
                        strength_model=float(peso), strength_clip=float(peso))
            model, clip = [k, 0], [k, 1]
    g["4"] = node("CLIPTextEncode", clip=clip, text=a.positivo)
    g["5"] = node("CLIPTextEncode", clip=clip, text=a.negativo)
    g["6"] = node("EmptyLatentImage", width=a.largura or w, height=a.altura or h, batch_size=1)
    g["7"] = node("KSampler", model=model, positive=["4", 0], negative=["5", 0], latent_image=["6", 0],
                  seed=a.seed, steps=a.steps or steps, cfg=a.cfg or cfg,
                  sampler_name=a.sampler or sampler, scheduler=a.scheduler or sched, denoise=1.0)
    g["8"] = node("VAEDecode", samples=["7", 0], vae=vae)
    g["9"] = node("SaveImage", images=["8", 0], filename_prefix="personagem")
    return g

p = argparse.ArgumentParser()
p.add_argument("--familia", choices=PADRAO, required=True)
for n in ("modelo", "positivo", "negativo", "saida"):
    p.add_argument(f"--{n}", required=True)
p.add_argument("--seed", type=int, required=True)
p.add_argument("--text-encoder", default="qwen_3_06b_base.safetensors")
p.add_argument("--vae", default="qwen_image_vae.safetensors")
p.add_argument("--lora", action="append", help="arquivo.safetensors:peso")
for n, t in (("largura", int), ("altura", int), ("steps", int), ("cfg", float), ("sampler", str), ("scheduler", str)):
    p.add_argument(f"--{n}", type=t)
a = p.parse_args()
with open(a.saida, "w", encoding="utf-8") as f:
    json.dump(montar(a), f, indent=2, ensure_ascii=False)
print(a.saida)
