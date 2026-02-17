import struct
import zlib
import math
import tkinter as tk
from tkinter import filedialog

class ImageProcessor:
    def __init__(self):
        self.pixels = []
        self.width = 0
        self.height = 0
    
    def read_png(self, filename):
        """Lê um arquivo PNG sem usar bibliotecas externas"""
        try:
            with open(filename, 'rb') as f:
                # Verifica assinatura PNG
                signature = f.read(8)
                if signature != b'\x89PNG\r\n\x1a\n':
                    print("Arquivo não é PNG válido. Criando imagem de teste...")
                    self.create_test_image()
                    return
                
                chunks = []
                while True:
                    length_data = f.read(4)
                    if not length_data:
                        break
                    length = struct.unpack('>I', length_data)[0]
                    chunk_type = f.read(4).decode('ascii')
                    chunk_data = f.read(length)
                    crc = f.read(4)
                    chunks.append((chunk_type, chunk_data))
                    
                    if chunk_type == 'IEND':
                        break
                
                self.process_png_chunks(chunks)
                
        except FileNotFoundError:
            print(f"Arquivo {filename} não encontrado. Criando imagem de teste...")
            self.create_test_image()
    
    def process_png_chunks(self, chunks):
        """Processa os chunks do PNG para extrair os pixels"""
        ihdr_data = None
        idat_data = b''
        
        for chunk_type, chunk_data in chunks:
            if chunk_type == 'IHDR':
                ihdr_data = chunk_data
                self.width = struct.unpack('>I', ihdr_data[0:4])[0]
                self.height = struct.unpack('>I', ihdr_data[4:8])[0]
                
            elif chunk_type == 'IDAT':
                idat_data += chunk_data
        
        if ihdr_data and idat_data:
            try:
                decompressed = zlib.decompress(idat_data)
                self.extract_pixels_from_png_data(decompressed)
            except:
                print("Erro ao descomprimir PNG. Criando imagem de teste...")
                self.create_test_image()
    
    def extract_pixels_from_png_data(self, data):
        """Extrai os pixels RGB dos dados descomprimidos do PNG"""
        self.pixels = []
        bytes_per_pixel = 3
        stride = self.width * bytes_per_pixel
        
        for y in range(self.height):
            filter_byte = 1
            start = y * (stride + filter_byte) + filter_byte
            
            for x in range(self.width):
                idx = start + x * bytes_per_pixel
                if idx + 2 < len(data):
                    r = data[idx]
                    g = data[idx + 1]
                    b = data[idx + 2]
                    self.pixels.append((r, g, b))
        
        if len(self.pixels) != self.width * self.height:
            print("Não foi possível extrair todos os pixels. Criando imagem de teste...")
            self.create_test_image()
    
    def create_test_image(self):
        """Cria uma imagem de teste simulando Lenna"""
        self.width = 256
        self.height = 256
        self.pixels = []
        
        print("Criando imagem de teste baseada em Lenna...")
        
        for y in range(self.height):
            for x in range(self.width):
                nx = x / self.width
                ny = y / self.height
                
                if ny < 0.5:
                    if nx < 0.4:
                        r = 100 + int(50 * math.sin(x * 0.1))
                        g = 60 + int(30 * math.cos(y * 0.1))
                        b = 40 + int(20 * math.sin(x * 0.05))
                    elif nx < 0.7:
                        r = 255
                        g = 200 + int(30 * math.sin(x * 0.1))
                        b = 180 + int(30 * math.cos(y * 0.1))
                    else:
                        r = 220
                        g = 180 + int(50 * math.sin(y * 0.1))
                        b = 100
                else:
                    if nx < 0.5:
                        r = 150
                        g = 100 + int(50 * math.cos(x * 0.1))
                        b = 200
                    else:
                        r = 50 + int(30 * math.sin((x + y) * 0.05))
                        g = 80 + int(40 * math.cos((x - y) * 0.05))
                        b = 120
                
                r = max(0, min(255, r))
                g = max(0, min(255, g))
                b = max(0, min(255, b))
                
                self.pixels.append((r, g, b))
    
    def save_ppm(self, filename, pixels):
        """Salva imagem no formato PPM"""
        with open(filename, 'wb') as f:
            f.write(b'P6\n')
            f.write(f"{self.width} {self.height}\n".encode())
            f.write(b"255\n")
            
            for r, g, b in pixels:
                f.write(struct.pack('BBB', r, g, b))
        
        print(f"Imagem salva como: {filename}")
    
    def rgb_to_grayscale(self, rgb_pixels):
        """Converte RGB para escala de cinza"""
        print("Convertendo para escala de cinza...")
        grayscale = []
        for r, g, b in rgb_pixels:
            gray = int(0.299 * r + 0.587 * g + 0.114 * b)
            grayscale.append((gray, gray, gray))
        return grayscale
    
    def grayscale_to_binary(self, grayscale_pixels, threshold=128):
        """Converte escala de cinza para preto e branco"""
        print("Convertendo para preto e branco...")
        binary = []
        for r, g, b in grayscale_pixels:
            value = 255 if r > threshold else 0
            binary.append((value, value, value))
        return binary
    
    def apply_dimensionality_reduction(self):
        """Aplica redução de dimensionalidade nas cores"""
        if not self.pixels:
            print("Nenhuma imagem carregada!")
            return None, None, None
        
        print(f"\nDimensões da imagem: {self.width}x{self.height}")
        print(f"--- REDUÇÃO DE DIMENSIONALIDADE ---")
        print(f"Original: RGB (3 canais = 24 bits/pixel)")
        
        grayscale = self.rgb_to_grayscale(self.pixels)
        print(f"Etapa 1: Escala de cinza (8 bits/pixel)")
        
        binary = self.grayscale_to_binary(grayscale)
        print(f"Etapa 2: Binário (1 bit/pixel)")
        
        return grayscale, binary
    
    def show_image_tkinter(self, pixels, title="Imagem"):
        """Mostra a imagem usando Tkinter"""
        # Cria janela
        root = tk.Toplevel()
        root.title(title)
        
        # Cria canvas para desenhar a imagem
        canvas = tk.Canvas(root, width=self.width, height=self.height)
        canvas.pack()
        
        # Converte pixels para formato PhotoImage
        img = tk.PhotoImage(width=self.width, height=self.height)
        
        # Desenha pixel a pixel (mais lento mas funciona sem bibliotecas)
        for y in range(self.height):
            for x in range(self.width):
                idx = y * self.width + x
                if idx < len(pixels):
                    r, g, b = pixels[idx]
                    color = f'#{r:02x}{g:02x}{b:02x}'
                    img.put(color, (x, y))
        
        canvas.create_image(0, 0, anchor=tk.NW, image=img)
        canvas.image = img  # Mantém referência
        
        root.update()
    
    def show_all_images(self, original, grayscale, binary):
        """Mostra todas as imagens em janelas separadas"""
        root = tk.Tk()
        root.withdraw()  # Esconde a janela principal
        
        # Cria janelas para cada imagem
        self.show_image_tkinter(original, "Original - RGB (24 bits)")
        self.show_image_tkinter(grayscale, "Escala de Cinza (8 bits)")
        self.show_image_tkinter(binary, "Binário (1 bit)")
        
        print("\n✅ Janelas abertas! Feche-as para continuar...")
        root.mainloop()

# Opção 2: Versão simplificada usando apenas ASCII (caso Tkinter não funcione)
def main_ascii():
    processor = ImageProcessor()
    
    print("=" * 60)
    print("REDUÇÃO DE DIMENSIONALIDADE - VERSÃO ASCII")
    print("=" * 60)
    
    processor.read_png("Lenna.png")
    grayscale, binary = processor.apply_dimensionality_reduction()
    
    if grayscale and binary:
        print("\n" + "=" * 60)
        print("VISUALIZAÇÃO ASCII")
        print("=" * 60)
        
        # Função simples para mostrar ASCII
        chars = " .:-=+*#%█"
        
        print("\nORIGINAL:")
        for y in range(0, processor.height, 4):
            line = ""
            for x in range(0, processor.width, 2):
                idx = y * processor.width + x
                if idx < len(processor.pixels):
                    r, g, b = processor.pixels[idx]
                    brightness = (r + g + b) // 3
                    line += chars[brightness * len(chars) // 256]
            print(line)
        
        print("\nESCALA DE CINZA:")
        for y in range(0, processor.height, 4):
            line = ""
            for x in range(0, processor.width, 2):
                idx = y * processor.width + x
                if idx < len(grayscale):
                    r, g, b = grayscale[idx]
                    line += chars[r * len(chars) // 256]
            print(line)
        
        print("\nBINÁRIO:")
        for y in range(0, processor.height, 4):
            line = ""
            for x in range(0, processor.width, 2):
                idx = y * processor.width + x
                if idx < len(binary):
                    r, g, b = binary[idx]
                    line += "█" if r > 128 else " "
            print(line)

# Opção 3: Versão com visualização gráfica usando Tkinter
def main_graphical():
    processor = ImageProcessor()
    
    print("=" * 60)
    print("REDUÇÃO DE DIMENSIONALIDADE - VERSÃO GRÁFICA")
    print("=" * 60)
    
    # Carrega a imagem
    processor.read_png("Lenna.png")
    
    # Aplica redução
    grayscale, binary = processor.apply_dimensionality_reduction()
    
    if grayscale and binary:
        # Salva os arquivos
        processor.save_ppm("Lenna_original.ppm", processor.pixels)
        processor.save_ppm("Lenna_cinza.ppm", grayscale)
        processor.save_ppm("Lenna_binario.ppm", binary)
        
        # Mostra as imagens na tela
        print("\nAbrindo janelas com as imagens...")
        processor.show_all_images(processor.pixels, grayscale, binary)

# Opção 4: Visualizador PPM simples (para arquivos já salvos)
class PPMViewer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Visualizador PPM")
    
    def read_ppm(self, filename):
        """Lê um arquivo PPM"""
        with open(filename, 'rb') as f:
            # Lê cabeçalho
            magic = f.readline().decode().strip()
            if magic != 'P6':
                raise ValueError("Não é um arquivo PPM válido")
            
            # Pula comentários
            line = f.readline().decode().strip()
            while line.startswith('#'):
                line = f.readline().decode().strip()
            
            # Lê dimensões
            width, height = map(int, line.split())
            
            # Lê max value
            max_val = int(f.readline().decode().strip())
            
            # Lê pixels
            data = f.read()
            pixels = []
            for i in range(0, len(data), 3):
                if i + 2 < len(data):
                    r = data[i]
                    g = data[i + 1]
                    b = data[i + 2]
                    pixels.append((r, g, b))
            
            return width, height, pixels
    
    def show_ppm(self, filename):
        """Mostra um arquivo PPM"""
        try:
            width, height, pixels = self.read_ppm(filename)
            
            # Cria canvas
            canvas = tk.Canvas(self.root, width=width, height=height)
            canvas.pack()
            
            # Cria imagem
            img = tk.PhotoImage(width=width, height=height)
            
            # Desenha pixels
            for y in range(height):
                for x in range(width):
                    idx = y * width + x
                    if idx < len(pixels):
                        r, g, b = pixels[idx]
                        color = f'#{r:02x}{g:02x}{b:02x}'
                        img.put(color, (x, y))
            
            canvas.create_image(0, 0, anchor=tk.NW, image=img)
            canvas.image = img
            
            self.root.title(f"PPM Viewer - {filename}")
            self.root.mainloop()
            
        except Exception as e:
            print(f"Erro ao abrir {filename}: {e}")

# Menu principal
def main():
    print("Escolha o método de visualização:")
    print("1 - Visualização ASCII (terminal)")
    print("2 - Visualização Gráfica (Tkinter)")
    print("3 - Visualizador PPM (para arquivos salvos)")
    
    choice = input("Opção (1/2/3): ").strip()
    
    if choice == "1":
        main_ascii()
    elif choice == "2":
        main_graphical()
    elif choice == "3":
        viewer = PPMViewer()
        filename = input("Nome do arquivo PPM: ").strip()
        viewer.show_ppm(filename)
    else:
        print("Opção inválida. Usando ASCII...")
        main_ascii()

if __name__ == "__main__":
    main()