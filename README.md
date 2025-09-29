# 🌊 Marine Detection - Procesador de Videos e Imágenes

Un procesador en tiempo real para detección de especies marinas en videos e imágenes usando modelos YOLO.

## 🚀 Características

- **Procesamiento en tiempo real** de videos con detección marina
- **Procesamiento instantáneo** de imágenes
- **Interfaz interactiva** con menús de selección
- **Grabación de videos procesados** con controles en tiempo real
- **Guardado automático** de imágenes procesadas
- **Múltiples formatos** soportados (MP4, AVI, JPG, PNG, etc.)
- **Modelos optimizados** para mejor rendimiento
- **Ajuste dinámico** del umbral de confianza

## 📋 Requisitos

- Python 3.8+
- OpenCV
- Ultralytics (YOLO)
- Videos e imágenes en formatos soportados

## 🛠️ Instalación

1. **Clona o descarga el proyecto**
2. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Uso

### Ejecución Básica
```bash
python video_processor.py
```

### Flujo de Trabajo
1. **Coloca tus archivos** en la carpeta `input/`
2. **Ejecuta el script** y sigue las instrucciones
3. **Selecciona** el archivo (video o imagen) a procesar
4. **Elige** el modelo de detección
5. **Configura** el umbral de confianza
6. **Procesa** y guarda los resultados

## 📁 Estructura del Proyecto

```
marine-detect-main/
├── input/                          # Archivos de entrada
│   ├── video1.mp4                  # Videos
│   ├── imagen1.jpg                 # Imágenes
│   └── ...
├── models/                         # Modelos normales
│   ├── FishInv.pt                  # Detección de peces
│   ├── FishInv.onnx
│   └── MegaFauna.pt                # Detección de megafauna
├── models_optimized/               # Modelos optimizados
│   ├── FishInv_optimized_ultra_rápido.pt
│   └── FishInv_optimized_ultra_rápido.onnx
├── output/                         # Archivos procesados
│   ├── processed_video_FishInv_20250116_143022.mp4
│   └── processed_imagen_FishInv_20250116_143045.jpg
├── video_processor.py              # Script principal
├── requirements.txt                # Dependencias
└── README.md                       # Este archivo
```

## 🎯 Formatos Soportados

### Videos
- MP4, AVI, MOV, MKV, WMV

### Imágenes
- JPG, JPEG, PNG, BMP, TIFF, TIF

### Modelos
- .pt (PyTorch)
- .onnx (ONNX)

## 🎮 Controles

### Para Videos
| Tecla | Acción |
|-------|--------|
| `q` | Salir de la aplicación |
| `p` | Pausar/Reanudar |
| `s` | Guardar frame actual como imagen |
| `r` | Iniciar/Detener grabación de video |
| `+` o `=` | Aumentar umbral de confianza |
| `-` | Disminuir umbral de confianza |

### Para Imágenes
| Tecla | Acción |
|-------|--------|
| `s` | Guardar con nombre personalizado |
| Cualquier otra | Cerrar visualización |

## 📊 Información en Pantalla

Durante el procesamiento se muestra:
- **FPS actual** del procesamiento
- **Número de frame** actual (videos)
- **Umbral de confianza** configurado
- **Modelo** en uso
- **Estado de grabación** (🔴 GRABANDO)
- **Resolución** del archivo

## 🔧 Configuración

### Umbral de Confianza
- **Rango:** 0.1 - 1.0
- **Por defecto:** 0.5
- **Ajuste:** Durante la reproducción con `+` y `-`

### Modelos Disponibles
- **FishInv** - Detección de peces e invertebrados marinos
- **MegaFauna** - Detección de megafauna marina (tortugas, tiburones, etc.)
- **Modelos Optimizados** - Versiones más rápidas para procesamiento en tiempo real

## 📝 Ejemplos de Uso

### Procesar un Video
```bash
python video_processor.py
# Selecciona: 1. video1.mp4 (video)
# Selecciona: 1. FishInv.pt (normal)
# Confianza: 0.5
# Presiona 'r' para grabar
```

### Procesar una Imagen
```bash
python video_processor.py
# Selecciona: 2. imagen1.jpg (image)
# Selecciona: 2. MegaFauna.pt (normal)
# Confianza: 0.7
# Presiona 's' para guardar con nombre personalizado
```


## 📸 Muestras de Resultados

### Imagen (Antes vs Después)

| Antes (entrada) | Después (procesado) |
|---|---|
| ![Entrada](input/pez%20cirujano.jpg) | ![Procesado](output/processed_pez%20cirujano_FishInv_20250926_155847.jpg) |

### Video de ejemplo

- **Entrada:** `input/Buceo en el Caribe.mp4`
- **Procesado:** [`output/processed_FishInv_20250916_102736.mp4`](output/processed_FishInv_20250916_102736.mp4)


## 📈 Rendimiento

### Recomendaciones por Hardware

**GPU NVIDIA (Recomendado)**
- Usa modelos .pt para mejor rendimiento
- FPS: 30-60+ dependiendo del modelo

**CPU solamente**
- Usa modelos optimizados .onnx
- FPS: 5-15 dependiendo del hardware

**Dispositivos móviles/embebidos**
- Usa modelos ultra optimizados
- Reduce resolución de entrada

## 🤝 Contribuciones

Este proyecto está basado en el código original de `marine-detect` y utiliza las mismas dependencias y modelos.

### Cómo Contribuir
1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request


## 👥 Autores

- **Eléonore Charles** - Autor original del proyecto marine-detect
- **Contribuidores** - Mejoras y funcionalidades adicionales

## 🙏 Agradecimientos

- [Ultralytics](https://github.com/ultralytics/ultralytics) por el framework YOLO
- [OpenCV](https://opencv.org/) por el procesamiento de imágenes y videos
- Orange Business Services por el proyecto original marine-detect

## 📞 Soporte

Si encuentras algún problema o tienes preguntas:

1. Verifica que todas las dependencias estén instaladas correctamente
2. Asegúrate de que los modelos estén en las carpetas correctas
3. Abre un issue en el repositorio

---

**¡Disfruta detectando especies marinas! 🐠🦈🐢**
