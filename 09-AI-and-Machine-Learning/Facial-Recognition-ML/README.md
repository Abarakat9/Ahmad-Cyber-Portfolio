# Facial Recognition System Using AI and Python

**Lead software developer · ITEC 612 · Group 1 · University of Kansas**

Tools: Python, dlib, face_recognition, NumPy, SVM, KNN, Logistic Regression, Cosine Similarity

A complete facial recognition pipeline in Python, from raw image collection through preprocessing, face detection, embedding generation, and classification. This was a four-person team project. I wrote the preprocessing script and the feature extraction pipeline. All four classifiers reached 100% accuracy on a small 20-image test set, too small a sample to predict real-world performance.

**On this page:** [Introduction](#introduction) | [Project Stages](#project-stages) | [Methodology](#methodology) | [Results](#results-and-comparison) | [Challenges](#challenges-faced) | [Ethics](#ethical-reflection) | [My Role](#team-contribution-and-my-role) | [Probability and AI Confidence](#probability-and-ai-confidence)

## Introduction

The goal of this project is to build a facial recognition system that can identify individuals from images using artificial intelligence techniques. The system spans the full pipeline from raw data collection through preprocessing, feature extraction, and classification.

A facial recognition system can identify or verify a person by analyzing patterns in their face. It typically works in three steps:

1. Detect a face in an image.
2. Extract numerical features, called **embeddings**, that capture the unique geometry of the face.
3. Compare those features against known individuals using a classification model.

Facial recognition has broad real-world applications:

- Security and surveillance
- Phone and device unlocking, such as Apple's Face ID
- Law enforcement identification
- Airport check-in automation
- Social media photo tagging
- Access control for restricted areas

These systems rely on a combination of computer vision and machine learning to function accurately and efficiently.

## Project Stages

### Stage 1: Data collection and preprocessing

The team collected images of 10 well-known celebrities from publicly available sources and organized them into a structured dataset with train, validation, and test splits. I wrote a preprocessing script to resize all images to 224x224 pixels, convert them to the RGB color space, and normalize pixel values to a 0 to 1 range. The preprocessed images were saved as NumPy arrays for efficient use later in the pipeline.

### Stage 2: Detection, alignment, and embeddings

Using dlib's HOG-based frontal face detector and 68-point facial landmark predictor, the pipeline:

1. Detected faces in each image
2. Cropped them with padding
3. Aligned them by leveling the eyes with an affine rotation
4. Resized them to a uniform 224x224
5. Generated 128-dimensional face embeddings with the `face_recognition` library

The outputs included aligned face images, a compressed embeddings file (`face_embeddings.npz`), a failure report, and five sample visualizations showing each stage of the pipeline.

### Stage 3: Recognition models and evaluation

Four classifiers were trained on the 128-dimensional face embeddings: Support Vector Machine (SVM), K-Nearest Neighbors (KNN), Logistic Regression, and Cosine Similarity-based nearest neighbor matching. Each model was evaluated on the held-out test set using accuracy, precision, recall, and F1-score.

## Methodology

### Dataset

The dataset consists of images of 10 celebrities: Angelina Jolie, Beyonce, Jennifer Lawrence, Megan Fox, Neil Patrick Harris, Robert Downey Jr., Taylor Swift, Tom Hanks, Tom Holland, and Will Smith. Each split contains one folder per individual, with approximately 6 to 9 training images per person and 1 to 3 images in validation and test.

| Split | Images collected | Embeddings produced |
|---|---|---|
| Training | 69 | 68 |
| Validation | 17 | 16 |
| Test | 20 | 20 |
| **Total** | **106** | **104** |

### Embedding generation

The `face_recognition` library uses a deep neural network, based on the ResNet architecture, to produce a 128-dimensional vector for each face. These embeddings capture the essential geometric and structural features of each face in a compact numerical form.

Before embedding generation, each image passed through the full preprocessing pipeline: face detection, bounding box extraction with padding, eye-based alignment using dlib's 68-point landmark predictor, resizing to 224x224, and pixel normalization.

Two images did not make it. One (Tom Hanks, training set) failed face detection entirely, and one (Will Smith, validation set) failed at the embedding stage.

### Training and evaluation

The training embeddings and labels were used to fit each classifier. The validation set was used to confirm performance during development, and the test set served as the final unseen evaluation set.

| Model | Setup |
|---|---|
| SVM | Linear kernel, regularization parameter C=1.0, trained directly on the 128-dimensional embeddings |
| KNN | k=3 neighbors, Euclidean distance as the distance metric |
| Logistic Regression | Multinomial formulation, maximum of 1000 iterations |
| Cosine Similarity | Computed the similarity between each test embedding and all training embeddings, then assigned the label of the most similar training sample (effectively a 1-nearest-neighbor classifier using cosine distance) |

## Results and Comparison

All four models achieved 100% accuracy on both the validation and test sets.

| Model | Validation accuracy | Test accuracy |
|---|---|---|
| SVM (linear kernel) | 100% | 100% |
| KNN (k=3, Euclidean) | 100% | 100% |
| Logistic Regression | 100% | 100% |
| Cosine Similarity (1-NN) | 100% | 100% |

Per-class precision, recall, and F1-score were all 1.00 for every individual across all four models. The confusion matrices were perfect diagonal matrices with zero off-diagonal entries, meaning no celebrity in the test set was misclassified.

**Interpreting the result.** With just 20 test images, a single error would have changed the accuracy by five percentage points. The library's underlying deep network produces embeddings that are highly discriminative, meaning the 10 individuals are well separated in the 128-dimensional embedding space. With only 10 classes and 20 test samples, even simple classifiers like KNN and cosine similarity can tell them apart without error.

**Which model is best?** Because all models performed identically, there is no single "best" model in terms of raw accuracy. In a practical sense, SVM and Logistic Regression generally predict faster on larger datasets and are more robust to noise, while KNN and Cosine Similarity are simpler to implement and interpret. For this dataset size, all four are equally effective. That is a finding in itself: at this scale the model choice doesn't matter, the embedding quality does.

There were no common misclassifications to report. However, this level of performance is unlikely to hold on a larger, more challenging dataset with more individuals, greater variation in lighting and pose, or lower-quality images.

## Challenges Faced

- **Inconsistent folder naming.** Some folders used abbreviated or slightly different names for the same person across the train, validation, and test splits (for example, "Beyonce" vs. "Beyonce T" vs. "Beyonce V," or "RDJ" vs. "Robert Downey Jr T"). We resolved this with a name normalization map so that labels matched correctly across all splits.
- **Small dataset.** We had only 6 to 9 training images per person. That was enough for the embedding-based approach to reach perfect accuracy, but it would not generalize well to a production system. Small datasets are prone to overfitting and do not capture the full variability of a person's appearance across different conditions.
- **Two failed images.** `Tom_Hanks_0001.jpg` (training set) failed at face detection, likely due to an unusual angle, occlusion, or low contrast that prevented dlib's HOG-based detector from finding a face. `Will_Smith_0003.jpg` (validation set) passed every stage up through alignment and preprocessing but failed at embedding generation, meaning the `face_recognition` library could not produce a valid encoding from the processed image.
- **File and path issues.** The team worked across different environments (local machines, Google Colab, GitHub). Differences in file paths, zip structures, and operating systems occasionally caused scripts to fail until we standardized the paths.
- **The 100% accuracy itself.** It is a positive result, but it also represents a limitation. The dataset is not large or diverse enough to truly stress-test the models, so the results should be read as a proof of concept and not as evidence that these models would work in a real-world deployment.

## Ethical Reflection

Facial recognition technology raises significant ethical concerns.

**Bias and fairness.** Many face recognition models have been shown to perform worse on people with darker skin tones, women, and other underrepresented groups. Our dataset of 10 celebrities is not demographically balanced, and any system trained on a small, non-representative dataset risks reinforcing existing biases. A more responsible approach would involve testing across a diverse range of ages, ethnicities, genders, and lighting conditions.

**Privacy and consent.** The images used in this project are of public figures and came from publicly available sources, which partially mitigates consent concerns for an educational project. However, deploying facial recognition on everyday people without their knowledge or explicit consent is a serious violation of privacy. Laws like the GDPR in Europe and BIPA in Illinois regulate how biometric data can be collected and used.

**Misuse.** The potential for misuse is real. Facial recognition can be used for mass surveillance, tracking individuals without their knowledge, or enabling authoritarian control. Even well-intentioned deployments, like finding missing persons, can be repurposed for harmful ends if proper safeguards are not in place.

**Reliability.** Our models achieved perfect accuracy on a small test set, but that does not mean they are infallible. False positives (misidentifying someone) and false negatives (failing to recognize someone) both have consequences, especially in law enforcement, where a wrong identification could lead to a wrongful arrest. Any real-world deployment must account for error rates and include human oversight.

## Team Contribution and My Role

As lead software developer, I wrote two parts of the pipeline.

- **Preprocessing script** (`FacialRecognition.py`): resizing, RGB conversion, normalization, and saving to NumPy arrays.
- **Feature extraction pipeline** (`FeatureExtraction.py`): face detection, alignment, and embedding generation.

My three teammates handled the rest: managing the GitHub repository and dataset structure, collecting images and writing documentation, running the feature extraction pipeline end to end, collecting the failure report, generating the sample visualizations, and implementing the four recognition models.

The scripts live in the team's separate project repository. This page documents the work and the results.

## Conclusion and Future Work

This project demonstrated a complete facial recognition pipeline from raw image collection to identity classification. The key takeaway is that high-quality face embeddings, generated by a pre-trained deep neural network, make the classification task straightforward even for simple models. All four classifiers achieved perfect accuracy on the 10-person test set, which supports the embedding-based approach at this scale. With so few images per person, it was also a better fit than training a neural network from scratch.

Several improvements could strengthen this system:

1. **More people and more variety.** Expanding the dataset to 50 or more individuals, with greater variation in pose, lighting, expression, and image quality, would provide a more realistic test of model performance.
2. **Deep learning classifiers.** A fine-tuned convolutional neural network, or a siamese network for one-shot learning, could improve robustness.
3. **Real-time recognition.** Using a webcam feed would move the project from a batch processing pipeline to an interactive application.
4. **Data augmentation.** Random crops, flips, and brightness adjustments during training could help the models generalize better from limited data.
5. **Fairness testing.** Testing on a more demographically diverse dataset and reporting per-group accuracy would address fairness concerns and give a more honest assessment of the system's real-world readiness.

## Probability and AI Confidence

This is a separate exercise I wrote about how probability turns into a decision, and how that connects to AI confidence scores.

Probability and decision making are very important in creating an AI model. This exercise uses probability to turn raw data into actionable choices. Based on the weather, a person decides whether to play tennis today or just stay home. From a list of past observations of weather like "Sunny," "Rain," or "Overcast," we calculate `P(Play|Weather)`.

| Weather | What the past data showed | Probability of playing | Decision |
|---|---|---|---|
| Rain | "No" all 3 times | 0% (100% "No") | High confidence, stay home |
| Sunny | "Yes" 2 out of 3 times | 66.7% | Playing is the more logical choice, but there is no guarantee |

**Uncertainty and risk aversion.** When probabilities are close to 50%, uncertainty is at its highest. Even with sunny weather, one of the past observations was still a "No." To avoid risk, it is safer to stay home when the outcome is uncertain and the probability isn't high.

**The link to AI.** The percentages calculated here are simple examples of AI confidence scores. A classification model built in a tool like PyTorch doesn't have to give just a label. Its raw outputs can be turned into a probability distribution across all the possible labels. If the model's confidence score is below a certain level, the decision can be sent to a person so they can make the logical choice themselves.
