from pathlib import Path
from PIL import Image
import pillow_heif

PASTA_ENTRADA = Path(r"path\pasta")
PASTA_SAIDA   = PASTA_ENTRADA / "png"
RECURSIVO = True

def converter_heic_para_png(arquivo: Path):
    destino_dir = PASTA_SAIDA / arquivo.relative_to(PASTA_ENTRADA).parent
    destino_dir.mkdir(parents=True, exist_ok=True)

    destino = destino_dir / (arquivo.stem + ".png")
    if destino.exists():
        print(f"⏭ Já existe, pulando: {destino}")
        return

    heif = pillow_heif.read_heif(str(arquivo))
    img = Image.frombytes(heif.mode, heif.size, heif.data, "raw", heif.mode)

    img.save(destino, format="PNG", compress_level=6, optimize=True)
    print(f"✔ {arquivo.name} → {destino}")

def main():
    if not PASTA_ENTRADA.exists():
        print("❌ Pasta de entrada não existe.")
        return

    pillow_heif.register_heif_opener()
    PASTA_SAIDA.mkdir(parents=True, exist_ok=True)

    arquivos = [
        p for p in (PASTA_ENTRADA.rglob("*") if RECURSIVO else PASTA_ENTRADA.glob("*"))
        if p.is_file() and p.suffix.lower() in (".heic", ".heif")
    ]

    if not arquivos:
        print("⚠ Nenhum arquivo HEIC/HEIF encontrado.")
        return

    for arquivo in arquivos:
        try:
            converter_heic_para_png(arquivo)
        except Exception as e:
            print(f"❌ Erro em {arquivo}: {e}")

    print("\n✅ Conversão finalizada.")

if __name__ == "__main__":
    main()
