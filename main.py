import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
if "GEMINI_API_KEY" in os.environ:
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])

def evaluate_products_with_llm(mapping_data):
    """
    Evaluates each recommended product for a pet using Gemini to determine
    if it's a good fit based on the pet's profile.
    """
    generation_config = genai.types.GenerationConfig(
        response_mime_type="application/json",
        response_schema={
            "type": "object",
            "properties": {
                "keep": {"type": "boolean"},
                "rationale": {"type": "string"}
            },
            "required": ["keep", "rationale"]
        }
    )
    
    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash", 
        system_instruction="You are a pet expert evaluating product recommendations. Based on the pet profile and the product description, determine if it is a good fit. Set 'keep' to true or false. Provide a concise 'rationale' explaining why."
    )
    
    for pet in mapping_data:
        pet_profile = {
            "name": pet.get("pet_name"),
            "breed": pet.get("pet_breed"),
            "age": pet.get("pet_age"),
            "health": pet.get("pet_health"),
            "activity": pet.get("pet_activity"),
            "size": pet.get("pet_size")
        }
        
        for product in pet.get("recommended_products", []):
            product_info = {
                "name": product.get("product_name"),
                "description": product.get("product_desc"),
                "usage": product.get("usage_desc")
            }
            
            prompt = f"Pet Profile:\n{json.dumps(pet_profile, indent=2)}\n\nProduct Info:\n{json.dumps(product_info, indent=2)}"
            
            try:
                response = model.generate_content(prompt, generation_config=generation_config)
                result = json.loads(response.text)
                product["keep"] = result.get("keep", False)
                product["rationale"] = result.get("rationale", "Failed to evaluate.")
            except Exception as e:
                print(f"Error evaluating product {product.get('product_name')} for {pet.get('pet_name')}: {e}")
                product["keep"] = False
                product["rationale"] = f"Evaluation error: {str(e)}"
                
    return mapping_data

def get_animal_type(breed):
    """Infer animal type from the breed. Based on available data."""
    breed_lower = breed.lower()
    if 'cat' in breed_lower:
        return 'cat'
    return 'dog'

def map_products_to_pets(pets, products, top_n=5):
    """
    For each pet, creates a list of products by filtering by animal and size,
    then orders products by trend score (descending) and keeps top_n.
    """
    pet_product_mapping = []
    
    for pet in pets:
        pet_animal = get_animal_type(pet.get("pet_breed", ""))
        pet_size = pet.get("pet_size", "")
        
        # Filter products
        matched_products = []
        for prod in products:
            if prod.get("flag_animal") == pet_animal and prod.get("flag_size") == pet_size:
                matched_products.append(prod)
                
        # Sort by trend_score descending
        matched_products.sort(key=lambda x: x.get("trend_score", 0), reverse=True)
        
        # Keep only top_n
        top_products = matched_products[:top_n]
        
        pet_with_products = pet.copy()
        pet_with_products["recommended_products"] = top_products
        pet_product_mapping.append(pet_with_products)
        
    return pet_product_mapping

def main():
    # Load data
    try:
        with open("pets.json", "r", encoding="utf-8") as f:
            pets_data = json.load(f)
            
        with open("products.json", "r", encoding="utf-8") as f:
            products_data = json.load(f)
    except FileNotFoundError as e:
        print(f"Error loading files: {e}")
        return
        
    # Get mapping
    mapping = map_products_to_pets(pets_data, products_data, top_n=5)
    
    # Evaluate products
    print("Evaluating products with Gemini...")
    mapping = evaluate_products_with_llm(mapping)
    
    # Save the result
    with open("mapping.json", "w", encoding="utf-8") as f:
        json.dump(mapping, f, indent=4)
        
    print("Successfully saved mapping to mapping.json")

if __name__ == "__main__":
    main()
