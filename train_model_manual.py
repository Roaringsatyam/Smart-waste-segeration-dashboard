import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.models import Sequential
import matplotlib.pyplot as plt
import os
import zipfile

# --- STEP 1: VERIFY DATASET ---
# This script expects a folder named 'dataset-resized'
# to be in the SAME directory as this .py file.

data_dir = 'dataset-resized' 

if not os.path.exists(data_dir):
    print(f"--- ERROR ---")
    print(f"Folder not found: '{data_dir}'")
    print("Please make sure you have unzipped the Kaggle dataset")
    print(f"and that the '{data_dir}' folder is in the same directory as this script.")
else:
    print(f"Found data directory: {data_dir}")

    # --- STEP 2: PREPARE DATASET ---
    # Define image size and batch size
    IMG_HEIGHT = 224
    IMG_WIDTH = 224
    BATCH_SIZE = 32

    # Load training data
    print("Loading training data...")
    train_dataset = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        validation_split=0.2,  # Use 20% of the data for validation
        subset="training",
        seed=123,
        image_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE
    )

    # Load validation data
    print("Loading validation data...")
    validation_dataset = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        validation_split=0.2,
        subset="validation",
        seed=123,
        image_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE
    )

    # Get the class names (e.g., 'plastic', 'glass', 'metal')
    class_names = train_dataset.class_names
    num_classes = len(class_names)
    print(f"Found {num_classes} classes: {class_names}")

    # Configure dataset for performance
    AUTOTUNE = tf.data.AUTOTUNE
    train_dataset = train_dataset.cache().shuffle(1000).prefetch(buffer_size=AUTOTUNE)
    validation_dataset = validation_dataset.cache().prefetch(buffer_size=AUTOTUNE)

    # --- STEP 3: CREATE THE MODEL (TRANSFER LEARNING) ---
    print("Building model...")
    # We will add a data augmentation layer to prevent overfitting
    data_augmentation = keras.Sequential(
        [
            layers.RandomFlip("horizontal", input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
            layers.RandomRotation(0.1),
            layers.RandomZoom(0.1),
        ]
    )

    # Load a pre-trained base model (MobileNetV2)
    # We set include_top=False to remove its final classification layer.
    base_model = tf.keras.applications.MobileNetV2(
        input_shape=(IMG_HEIGHT, IMG_WIDTH, 3),
        include_top=False,
        weights='imagenet'
    )

    # Freeze the base model so we don't re-train it
    base_model.trainable = False

    # Create our new model by stacking layers
    model = Sequential([
        data_augmentation,          # 1. Augment the data
        layers.Rescaling(1./255),   # 2. Rescale pixel values
        base_model,                 # 3. The pre-trained base
        layers.GlobalAveragePooling2D(), # 4. Pool the features
        layers.Dense(128, activation='relu'), # 5. A new classification layer
        layers.Dropout(0.2),                  # 6. Dropout for regularization
        layers.Dense(num_classes, activation='softmax') # 7. The final output layer
    ])

    # --- STEP 4: COMPILE AND TRAIN THE MODEL ---
    print("Compiling the model...")
    model.compile(
        optimizer='adam',
        loss=tf.keras.losses.SparseCategoricalCrossentropy(),
        metrics=['accuracy']
    )

    # Print a summary
    model.summary()

    # Train the model
    EPOCHS = 10  # You can increase this if accuracy is low
    print(f"--- STARTING TRAINING (for {EPOCHS} epochs) ---")

    history = model.fit(
        train_dataset,
        validation_data=validation_dataset,
        epochs=EPOCHS
    )
    print("--- TRAINING COMPLETE ---")

    # --- STEP 5: EVALUATE AND SAVE THE MODEL ---
    print("Evaluating model performance...")
    acc = history.history['accuracy']
    val_acc = history.history['val_accuracy']

    # Plot training & validation accuracy
    plt.figure(figsize=(8, 4))
    plt.plot(acc, label='Training Accuracy')
    plt.plot(val_acc, label='Validation Accuracy')
    plt.legend(loc='lower right')
    plt.ylabel('Accuracy')
    plt.title('Training and Validation Accuracy')
    plt.savefig('training_history.png')
    print("Saved training history plot to 'training_history.png'")


    # Save the trained model to a file
    MODEL_FILE_NAME = "waste_model.h5"
    model.save(MODEL_FILE_NAME)