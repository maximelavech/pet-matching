# 🐾 Pet Matching Product Recommender

Welcome to the **Pet Matching Product Recommender**! This service intelligently matches pets with the perfect products tailored to their unique profiles, combining structured data filtering with advanced AI evaluation.

---

## 📥 Inputs

The core of our recommendation engine relies on two primary data sources:

### 1. Pet Profiles (`pets.json`)
Contains detailed information about each pet, including:
- **Demographics:** Name, sex, and age.
- **Physical Traits:** Breed and size classification (e.g., small, medium, large).
- **Lifestyle & Health:** Activity level (e.g., chill, hyper-active) and specific health notes (e.g., allergies, arthritis, sensitivities).

### 2. Product Catalog (`products.json`)
A comprehensive catalog of pet products, featuring:
- **Product Details:** Name, description, and usage instructions.
- **Suitability Flags:** Target animal type (e.g., cat, dog) and appropriate size.
- **Market Data:** A dynamic `trend_score` indicating the product's current popularity and performance. [e.g., Mentionlytics API could be used to create a trend score]

---

## ⚙️ The Recommendation Process

Our engine selects the best products for each pet through a robust, two-phase pipeline:

### Phase 1: Algorithmic Filtering 🔍
Before leveraging AI, we curate a baseline list of viable products for each pet:
1. **Animal & Size Matching:** The system infers the animal type from the pet's breed and strictly filters the product catalog to only include items that match both the pet's species and size designation.
2. **Trend Optimization:** The newly filtered list is sorted by the product's `trend_score` in descending order, ensuring we lead with the most popular and proven items.
3. **Top Selection:** The top 5 highest-trending products are seamlessly selected as preliminary recommendations.

### Phase 2: AI-Powered Evaluation 🧠
To guarantee the highest quality recommendations tailored to the pet's nuanced needs, the preliminary products undergo a personalized review:
- **Contextual Analysis:** We securely provide a state-of-the-art AI model (Google Gemini 2.5) with the pet's full profile (including nuanced health and activity levels) alongside the product's description and usage guidelines.
- **Expert Decision:** The AI, acting as an expert veterinary and lifestyle consultant, deeply evaluates the pairing.
- **Result Generation:** For each product, the AI returns a definitive `keep` decision (`true` or `false`) and a clear business-friendly `rationale` explaining *exactly why* the product is or isn't a perfect fit for that specific pet.

---

## 📤 Output

The final result is a comprehensively mapped dataset (`mapping.json`). Each pet profile is enriched with a curated list of top-trending products that have been both algorithmically matched and AI-vetted. This ensures high-confidence recommendations, resulting in maximum customer satisfaction and pet happiness!
