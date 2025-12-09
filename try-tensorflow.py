import tensorflow as tf

print("TensorFlow version:", tf.__version__)
print("Is TensorFlow built with CPU support only?")

# Check if GPU is detected
gpus = tf.config.list_physical_devices('GPU')
if not gpus:
    print("✅ TensorFlow is running on CPU (no GPU detected).")
else:
    print("⚠️ TensorFlow detected GPU:", gpus)