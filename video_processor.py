#!/usr/bin/env python3
"""
Script simple para procesar videos en tiempo real con detección marina.
Permite seleccionar videos de la carpeta input y elegir el modelo a usar.
"""

import os
import cv2
import glob
from ultralytics import YOLO
import time


class VideoProcessor:
    def __init__(self):
        self.input_folder = "input"
        self.models_folder = "models"
        self.models_optimized_folder = "models_optimized"
        self.current_model = None
        self.confidence_threshold = 0.5
        self.recording = False
        self.video_writer = None
        self.output_folder = "output"
        
    def get_available_media(self):
        """Obtiene la lista de videos e imágenes disponibles en la carpeta input"""
        video_extensions = ['*.mp4', '*.avi', '*.mov', '*.mkv', '*.wmv', 
                           '*.MP4', '*.AVI', '*.MOV', '*.MKV', '*.WMV']
        image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.tiff', '*.tif',
                           '*.JPG', '*.JPEG', '*.PNG', '*.BMP', '*.TIFF', '*.TIF']
        
        all_files = []
        
        # Buscar videos
        for ext in video_extensions:
            all_files.extend(glob.glob(os.path.join(self.input_folder, ext)))
        
        # Buscar imágenes
        for ext in image_extensions:
            all_files.extend(glob.glob(os.path.join(self.input_folder, ext)))
        
        # Eliminar duplicados manteniendo el orden
        unique_files = []
        seen = set()
        for file in all_files:
            basename = os.path.basename(file)
            if basename not in seen:
                unique_files.append(basename)
                seen.add(basename)
        
        return unique_files
    
    def get_file_type(self, filename):
        """Determina si un archivo es video o imagen"""
        video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv']
        image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']
        
        ext = os.path.splitext(filename)[1].lower()
        
        if ext in video_extensions:
            return 'video'
        elif ext in image_extensions:
            return 'image'
        else:
            return 'unknown'
    
    def get_available_models(self):
        """Obtiene la lista de modelos disponibles"""
        models = []
        
        # Modelos normales
        if os.path.exists(self.models_folder):
            for file in os.listdir(self.models_folder):
                if file.endswith(('.pt', '.onnx')):
                    models.append(os.path.join(self.models_folder, file))
        
        # Modelos optimizados
        if os.path.exists(self.models_optimized_folder):
            for file in os.listdir(self.models_optimized_folder):
                if file.endswith(('.pt', '.onnx')):
                    models.append(os.path.join(self.models_optimized_folder, file))
        
        return models
    
    def select_media(self):
        """Permite al usuario seleccionar un video o imagen"""
        media_files = self.get_available_media()
        
        if not media_files:
            print("❌ No se encontraron videos o imágenes en la carpeta 'input'")
            return None, None
        
        print("\n📁 Archivos disponibles:")
        for i, file in enumerate(media_files, 1):
            file_type = self.get_file_type(file)
            icon = "📹" if file_type == "video" else "🖼️" if file_type == "image" else "❓"
            print(f"  {i}. {icon} {file} ({file_type})")
        
        while True:
            try:
                choice = input(f"\nSelecciona un archivo (1-{len(media_files)}): ")
                choice_idx = int(choice) - 1
                
                if 0 <= choice_idx < len(media_files):
                    selected_file = media_files[choice_idx]
                    file_path = os.path.join(self.input_folder, selected_file)
                    file_type = self.get_file_type(selected_file)
                    print(f"✅ Archivo seleccionado: {selected_file} ({file_type})")
                    return file_path, file_type
                else:
                    print("❌ Selección inválida. Intenta de nuevo.")
            except ValueError:
                print("❌ Por favor ingresa un número válido.")
    
    def select_model(self):
        """Permite al usuario seleccionar un modelo"""
        models = self.get_available_models()
        
        if not models:
            print("❌ No se encontraron modelos en las carpetas 'models' o 'models_optimized'")
            return None
        
        print("\n🤖 Modelos disponibles:")
        for i, model in enumerate(models, 1):
            model_name = os.path.basename(model)
            folder = "optimizado" if "optimized" in model else "normal"
            print(f"  {i}. {model_name} ({folder})")
        
        while True:
            try:
                choice = input(f"\nSelecciona un modelo (1-{len(models)}): ")
                choice_idx = int(choice) - 1
                
                if 0 <= choice_idx < len(models):
                    selected_model = models[choice_idx]
                    print(f"✅ Modelo seleccionado: {os.path.basename(selected_model)}")
                    return selected_model
                else:
                    print("❌ Selección inválida. Intenta de nuevo.")
            except ValueError:
                print("❌ Por favor ingresa un número válido.")
    
    def set_confidence(self):
        """Permite al usuario configurar el umbral de confianza"""
        while True:
            try:
                conf = input(f"\n🎯 Umbral de confianza (0.1-1.0, actual: {self.confidence_threshold}): ")
                if conf.strip() == "":
                    break
                
                conf_value = float(conf)
                if 0.1 <= conf_value <= 1.0:
                    self.confidence_threshold = conf_value
                    print(f"✅ Umbral de confianza establecido: {self.confidence_threshold}")
                    break
                else:
                    print("❌ El umbral debe estar entre 0.1 y 1.0")
            except ValueError:
                print("❌ Por favor ingresa un número válido.")
    
    def process_video_realtime(self, video_path, model_path):
        """Procesa el video en tiempo real con detección"""
        print(f"\n🚀 Iniciando procesamiento en tiempo real...")
        print(f"📹 Video: {os.path.basename(video_path)}")
        print(f"🤖 Modelo: {os.path.basename(model_path)}")
        print(f"🎯 Confianza: {self.confidence_threshold}")
        print("\n📋 Controles:")
        print("  - Presiona 'q' para salir")
        print("  - Presiona 'p' para pausar/reanudar")
        print("  - Presiona 's' para guardar frame actual")
        print("  - Presiona 'r' para iniciar/detener grabación de video")
        print("  - Presiona '+' o '-' para ajustar confianza")
        
        # Cargar modelo
        try:
            model = YOLO(model_path)
            print("✅ Modelo cargado exitosamente")
        except Exception as e:
            print(f"❌ Error al cargar el modelo: {e}")
            return
        
        # Abrir video
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print(f"❌ Error al abrir el video: {video_path}")
            return
        
        # Obtener propiedades del video
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        print(f"📊 Resolución: {width}x{height}, FPS: {fps}")
        
        # Crear carpeta de salida si no existe
        os.makedirs(self.output_folder, exist_ok=True)
        
        paused = False
        frame_count = 0
        start_time = time.time()
        
        # Crear ventana
        cv2.namedWindow('Marine Detection - Tiempo Real', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('Marine Detection - Tiempo Real', 1200, 800)
        
        while True:
            if not paused:
                ret, frame = cap.read()
                if not ret:
                    print("📹 Fin del video alcanzado")
                    break
                
                frame_count += 1
                
                # Realizar detección
                results = model(frame, conf=self.confidence_threshold, verbose=False)
                
                # Dibujar resultados
                annotated_frame = results[0].plot()
                
                # Agregar información en pantalla
                elapsed_time = time.time() - start_time
                current_fps = frame_count / elapsed_time if elapsed_time > 0 else 0
                
                info_text = [
                    f"FPS: {current_fps:.1f}",
                    f"Frame: {frame_count}",
                    f"Confianza: {self.confidence_threshold:.2f}",
                    f"Modelo: {os.path.basename(model_path)}"
                ]
                
                # Agregar estado de grabación
                if self.recording:
                    info_text.append("🔴 GRABANDO")
                    # Agregar indicador visual de grabación
                    cv2.circle(annotated_frame, (width - 30, 30), 10, (0, 0, 255), -1)
                
                for i, text in enumerate(info_text):
                    cv2.putText(annotated_frame, text, (10, 30 + i * 25), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                
                # Escribir frame al video si está grabando
                self.write_frame(annotated_frame)
                
                # Mostrar frame
                cv2.imshow('Marine Detection - Tiempo Real', annotated_frame)
            
            # Manejar teclas
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                print("👋 Cerrando aplicación...")
                break
            elif key == ord('p'):
                paused = not paused
                status = "Pausado" if paused else "Reanudado"
                print(f"⏸️ {status}")
            elif key == ord('s'):
                # Guardar frame actual
                if not paused:
                    filename = f"frame_{frame_count}_{int(time.time())}.jpg"
                    cv2.imwrite(filename, annotated_frame)
                    print(f"💾 Frame guardado: {filename}")
            elif key == ord('+') or key == ord('='):
                self.confidence_threshold = min(1.0, self.confidence_threshold + 0.05)
                print(f"🎯 Confianza aumentada: {self.confidence_threshold:.2f}")
            elif key == ord('-'):
                self.confidence_threshold = max(0.1, self.confidence_threshold - 0.05)
                print(f"🎯 Confianza disminuida: {self.confidence_threshold:.2f}")
            elif key == ord('r'):
                if not self.recording:
                    # Iniciar grabación
                    model_name = os.path.splitext(os.path.basename(model_path))[0]
                    self.start_recording(width, height, fps, model_name)
                else:
                    # Detener grabación
                    self.stop_recording()
        
        # Limpiar recursos
        cap.release()
        cv2.destroyAllWindows()
        # Limpiar grabación si estaba activa
        if self.recording:
            self.stop_recording()
        
        print("✅ Procesamiento completado")
    
    def process_image(self, image_path, model_path):
        """Procesa una imagen con detección y la guarda"""
        print(f"\n🚀 Procesando imagen...")
        print(f"🖼️ Imagen: {os.path.basename(image_path)}")
        print(f"🤖 Modelo: {os.path.basename(model_path)}")
        print(f"🎯 Confianza: {self.confidence_threshold}")
        
        # Cargar modelo
        try:
            model = YOLO(model_path)
            print("✅ Modelo cargado exitosamente")
        except Exception as e:
            print(f"❌ Error al cargar el modelo: {e}")
            return
        
        # Cargar imagen
        try:
            image = cv2.imread(image_path)
            if image is None:
                print(f"❌ Error al cargar la imagen: {image_path}")
                return
            print("✅ Imagen cargada exitosamente")
        except Exception as e:
            print(f"❌ Error al cargar la imagen: {e}")
            return
        
        # Realizar detección
        print("🔍 Realizando detección...")
        results = model(image, conf=self.confidence_threshold, verbose=False)
        
        # Dibujar resultados
        annotated_image = results[0].plot()
        
        # Agregar información en la imagen
        height, width = annotated_image.shape[:2]
        info_text = [
            f"Modelo: {os.path.basename(model_path)}",
            f"Confianza: {self.confidence_threshold:.2f}",
            f"Resolución: {width}x{height}"
        ]
        
        for i, text in enumerate(info_text):
            cv2.putText(annotated_image, text, (10, 30 + i * 25), 
                      cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Generar nombre del archivo de salida
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        model_name = os.path.splitext(os.path.basename(model_path))[0]
        original_name = os.path.splitext(os.path.basename(image_path))[0]
        output_filename = f"processed_{original_name}_{model_name}_{timestamp}.jpg"
        output_path = os.path.join(self.output_folder, output_filename)
        
        # Guardar imagen procesada
        try:
            cv2.imwrite(output_path, annotated_image)
            print(f"💾 Imagen procesada guardada: {output_filename}")
            
            # Mostrar imagen procesada
            cv2.namedWindow('Imagen Procesada', cv2.WINDOW_NORMAL)
            cv2.resizeWindow('Imagen Procesada', 1200, 800)
            cv2.imshow('Imagen Procesada', annotated_image)
            
            print("\n📋 Controles:")
            print("  - Presiona cualquier tecla para cerrar")
            print("  - Presiona 's' para guardar con otro nombre")
            
            while True:
                key = cv2.waitKey(0) & 0xFF
                if key == ord('s'):
                    # Guardar con nombre personalizado
                    custom_name = input("Ingresa el nombre del archivo (sin extensión): ")
                    if custom_name.strip():
                        custom_path = os.path.join(self.output_folder, f"{custom_name.strip()}.jpg")
                        cv2.imwrite(custom_path, annotated_image)
                        print(f"💾 Imagen guardada como: {custom_name.strip()}.jpg")
                else:
                    break
            
            cv2.destroyAllWindows()
            print("✅ Procesamiento de imagen completado")
            
        except Exception as e:
            print(f"❌ Error al guardar la imagen: {e}")
    
    def start_recording(self, width, height, fps, model_name):
        """Inicia la grabación del video procesado"""
        if self.recording:
            return
        
        # Generar nombre del archivo de salida
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        output_filename = f"processed_{model_name}_{timestamp}.mp4"
        output_path = os.path.join(self.output_folder, output_filename)
        
        # Configurar codec y crear VideoWriter
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        self.video_writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        if self.video_writer.isOpened():
            self.recording = True
            print(f"🔴 Grabación iniciada: {output_filename}")
        else:
            print("❌ Error al iniciar la grabación")
            self.video_writer = None
    
    def stop_recording(self):
        """Detiene la grabación del video"""
        if not self.recording or self.video_writer is None:
            return
        
        self.video_writer.release()
        self.video_writer = None
        self.recording = False
        print("⏹️ Grabación detenida")
    
    def write_frame(self, frame):
        """Escribe un frame al video si está grabando"""
        if self.recording and self.video_writer is not None:
            self.video_writer.write(frame)
    
    def run(self):
        """Función principal que ejecuta el procesador"""
        print("🌊 Marine Detection - Procesador de Videos e Imágenes")
        print("=" * 60)
        
        # Seleccionar archivo (video o imagen)
        file_path, file_type = self.select_media()
        if not file_path:
            return
        
        # Seleccionar modelo
        model_path = self.select_model()
        if not model_path:
            return
        
        # Configurar confianza
        self.set_confidence()
        
        # Procesar según el tipo de archivo
        if file_type == 'video':
            self.process_video_realtime(file_path, model_path)
        elif file_type == 'image':
            self.process_image(file_path, model_path)
        else:
            print(f"❌ Tipo de archivo no soportado: {file_type}")


def main():
    """Función principal"""
    try:
        processor = VideoProcessor()
        processor.run()
    except KeyboardInterrupt:
        print("\n👋 Aplicación interrumpida por el usuario")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")


if __name__ == "__main__":
    main()
