# Hybrid Model Architecture - Lucidchart AI Prompt
## وصف مختصر ومحسّن لـ Lucidchart AI

---

## 🎯 READY-TO-USE PROMPT FOR LUCIDCHART AI

Copy and paste this prompt directly into Lucidchart AI:

---

**Create a hybrid deep learning model architecture diagram with 4 main components arranged horizontally from left to right:**

**Component 1 - Autoencoder (Left, Teal #3FA7A1):**
- Show Encoder: Input (d features) → FC Layer 128 → FC Layer 64 → Latent Space (32 dimensions)
- Show Latent Space as highlighted box: z ∈ R^32
- Show Decoder: Latent 32 → FC Layer 64 → FC Layer 128 → Output (d features)
- Output arrow labeled: "Latent z (32-dim)"

**Component 2 - SOM (Center-Left, Teal #3FA7A1):**
- Show 10×10 grid visualization (100 neurons)
- Label: "BMU: arg min ||z - w_i||"
- Input arrow from Autoencoder: "Latent z (32-dim)"
- Output: "SOM Features"

**Component 3 - Attention (Center-Right, Teal #3FA7A1):**
- Show flow: Global Pooling → Bottleneck FC (32→4→32) → Sigmoid → Element-wise Multiplication
- Input arrow from Autoencoder: "Latent z (32-dim)" (parallel to SOM)
- Output arrow labeled: "Attended Features h̃ (32-dim)"

**Component 4 - DBN (Right, Teal #3FA7A1):**
- Show vertical stack: RBM1 (32→256) → RBM2 (256→128) → RBM3 (128→64) → Softmax (K classes)
- Input arrow from Attention: "Attended Features h̃ (32-dim)"
- Output arrow labeled: "Class Probabilities p = (p₁, ..., pₖ)"

**Data Flow Connections:**
- Solid arrow: Input → Autoencoder → Latent z
- Two solid arrows from Latent z: one to SOM, one to Attention (both labeled "Latent z (32-dim)")
- Solid arrow: Attention → DBN (labeled "Attended Features h̃ (32-dim)")
- Solid arrow: DBN → Output (labeled "Class Probabilities p")

**Loss Function Box (Bottom-Center, Orange #FFE0B2):**
- Formula: "L_total = λ_CE·L_CE + λ_AE·L_AE + λ_SOM·L_SOM"
- Weights: "λ_CE=1.0, λ_AE=0.5, λ_SOM=0.5"
- Connect with arrows: Autoencoder → L_AE, SOM → L_SOM, DBN → L_CE

**Color Scheme:**
- All model components (Autoencoder, SOM, Attention, DBN): Soft Teal #3FA7A1
- Loss Function: Light Orange #FFE0B2
- Input/Output: Light Gray #F5F7FA

**Title:** "Hybrid Deep Learning Model Architecture" at top

---

## 📋 SIMPLIFIED VERSION (Even Shorter)

**For Lucidchart AI - Copy this:**

Create a horizontal architecture diagram: Autoencoder (Encoder d→128→64→32, Latent z∈R^32, Decoder 32→64→128→d) → splits to SOM (10×10 grid) and Attention (32→4→32 bottleneck) in parallel → Attention output → DBN (RBM1 32→256, RBM2 256→128, RBM3 128→64, Softmax K classes) → Output. Loss function at bottom: L_total = λ_CE·L_CE + λ_AE·L_AE + λ_SOM·L_SOM. Colors: Components #3FA7A1, Loss #FFE0B2.

