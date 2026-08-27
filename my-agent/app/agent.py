# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

MODEL = "gemini-3.6-flash"

# Mock Grocery Store Database: 40 Bread Products
BREAD_DATABASE = [
    # --- Burger Buns (14 products) ---
    {
        "id": "BREAD-001",
        "name": "Artisan Hearth Organic Sourdough Burger Buns",
        "brand": "Artisan Hearth",
        "category": "burger_bun",
        "has_sesame": False,
        "ingredients": ["Organic Wheat Flour", "Water", "Wild Sourdough Starter", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 4,
        "is_real_food": True,
        "reason": "Only 4 simple whole ingredients. No bioengineered additives or artificial preservatives."
    },
    {
        "id": "BREAD-002",
        "name": "Artisan Hearth Organic Sesame Burger Buns",
        "brand": "Artisan Hearth",
        "category": "burger_bun",
        "has_sesame": True,
        "ingredients": ["Organic Wheat Flour", "Water", "Wild Sourdough Starter", "Organic Sesame Seeds", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 5,
        "is_real_food": True,
        "reason": "Clean 5 ingredients including organic sesame seeds. Free from bioengineered ingredients."
    },
    {
        "id": "BREAD-003",
        "name": "SuperValue Classic Burger Buns",
        "brand": "SuperValue",
        "category": "burger_bun",
        "has_sesame": False,
        "ingredients": ["Enriched Wheat Flour", "Water", "High Fructose Corn Syrup", "Yeast", "Bioengineered Soybean Oil", "Salt", "Calcium Propionate", "Monoglycerides", "Sodium Stearoyl Lactylate", "Azodicarbonamide", "Bioengineered Corn Starch", "DATEM", "Soy Flour", "Sorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 14,
        "is_real_food": False,
        "reason": "Contains bioengineered ingredients (soybean oil, corn starch), High Fructose Corn Syrup, and 14 ultra-processed additives/preservatives."
    },
    {
        "id": "BREAD-004",
        "name": "SuperValue Sesame Burger Buns",
        "brand": "SuperValue",
        "category": "burger_bun",
        "has_sesame": True,
        "ingredients": ["Enriched Wheat Flour", "Water", "High Fructose Corn Syrup", "Sesame Seeds", "Bioengineered Soybean Oil", "Salt", "Calcium Propionate", "Monoglycerides", "Sodium Stearoyl Lactylate", "AZODICARBONAMIDE", "Bioengineered Corn Starch", "DATEM", "Soy Flour", "Sorbic Acid", "Calcium Sulfate"],
        "is_bioengineered": True,
        "ingredient_count": 15,
        "is_real_food": False,
        "reason": "Contains bioengineered ingredients, High Fructose Corn Syrup, dough conditioners, and 15 ingredients."
    },
    {
        "id": "BREAD-005",
        "name": "Golden Oven Soft Brioche Burger Buns",
        "brand": "Golden Oven",
        "category": "burger_bun",
        "has_sesame": False,
        "ingredients": ["Enriched Flour", "Water", "Sugar", "Eggs", "Butter", "Bioengineered Soybean Oil", "Bioengineered Corn Syrup", "Salt", "Calcium Propionate", "Yellow 5", "Yellow 6", "Artificial Flavor", "Mono and Diglycerides", "Sodium Stearoyl Lactylate", "Enzyme", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 16,
        "is_real_food": False,
        "reason": "Contains bioengineered ingredients, artificial dyes (Yellow 5, Yellow 6), artificial flavors, and 16 ingredients."
    },
    {
        "id": "BREAD-006",
        "name": "Golden Oven Sesame Brioche Buns",
        "brand": "Golden Oven",
        "category": "burger_bun",
        "has_sesame": True,
        "ingredients": ["Enriched Flour", "Water", "Sugar", "Eggs", "Butter", "Sesame Seeds", "Bioengineered Soybean Oil", "Bioengineered Corn Syrup", "Salt", "Calcium Propionate", "Yellow 5", "Yellow 6", "Artificial Flavor", "Mono and Diglycerides", "Sodium Stearoyl Lactylate", "Enzyme", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 17,
        "is_real_food": False,
        "reason": "Contains bioengineered soy/corn derivatives, artificial colors, and 17 ingredients."
    },
    {
        "id": "BREAD-007",
        "name": "Nature's Bakery 100% Whole Wheat Burger Buns",
        "brand": "Nature's Bakery",
        "category": "burger_bun",
        "has_sesame": False,
        "ingredients": ["Organic Whole Wheat Flour", "Filtered Water", "Organic Honey", "Organic Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 5,
        "is_real_food": True,
        "reason": "Made with 5 organic whole ingredients, naturally sweetened with honey, no bioengineered ingredients."
    },
    {
        "id": "BREAD-008",
        "name": "Nature's Bakery Sesame Whole Wheat Buns",
        "brand": "Nature's Bakery",
        "category": "burger_bun",
        "has_sesame": True,
        "ingredients": ["Organic Whole Wheat Flour", "Filtered Water", "Organic Honey", "Organic Sesame Seeds", "Organic Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 6,
        "is_real_food": True,
        "reason": "Whole grain recipe with 6 clean ingredients and organic sesame seeds."
    },
    {
        "id": "BREAD-009",
        "name": "WonderBake Jumbo Hamburger Buns",
        "brand": "WonderBake",
        "category": "burger_bun",
        "has_sesame": False,
        "ingredients": ["Enriched Bleached Flour", "Water", "High Fructose Corn Syrup", "Bioengineered Canola Oil", "Salt", "Calcium Sulfate", "Calcium Propionate", "Potassium Sorbate", "Bioengineered Soy Lecithin", "Sodium Stearoyl Lactylate", "Ethoxylated Mono-and Diglycerides", "Monocalcium Phosphate", "Ammonium Sulfate", "Calcium Peroxide", "Azodicarbonamide", "Enzymes", "Ascorbic Acid", "Soy Flour"],
        "is_bioengineered": True,
        "ingredient_count": 18,
        "is_real_food": False,
        "reason": "Extremely high ingredient count (18 ingredients), bioengineered canola/soy, HFCS, and bleaching agents."
    },
    {
        "id": "BREAD-010",
        "name": "WonderBake Sesame Seed Jumbo Buns",
        "brand": "WonderBake",
        "category": "burger_bun",
        "has_sesame": True,
        "ingredients": ["Enriched Bleached Flour", "Water", "High Fructose Corn Syrup", "Sesame Seeds", "Bioengineered Canola Oil", "Salt", "Calcium Sulfate", "Calcium Propionate", "Potassium Sorbate", "Bioengineered Soy Lecithin", "Sodium Stearoyl Lactylate", "Ethoxylated Mono-and Diglycerides", "Monocalcium Phosphate", "Ammonium Sulfate", "Calcium Peroxide", "Azodicarbonamide", "Enzymes", "Ascorbic Acid", "Soy Flour"],
        "is_bioengineered": True,
        "ingredient_count": 19,
        "is_real_food": False,
        "reason": "Contains 19 ingredients, bioengineered ingredients, bleached flour, and high fructose corn syrup."
    },
    {
        "id": "BREAD-011",
        "name": "Rustic Miller Ancient Grains Burger Buns",
        "brand": "Rustic Miller",
        "category": "burger_bun",
        "has_sesame": False,
        "ingredients": ["Organic Spelt Flour", "Water", "Organic Millet", "Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 5,
        "is_real_food": True,
        "reason": "Minimalist ancient grain recipe with only 5 whole ingredients."
    },
    {
        "id": "BREAD-012",
        "name": "Rustic Miller Sesame Ancient Grain Buns",
        "brand": "Rustic Miller",
        "category": "burger_bun",
        "has_sesame": True,
        "ingredients": ["Organic Spelt Flour", "Water", "Organic Millet", "Organic Sesame Seeds", "Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 6,
        "is_real_food": True,
        "reason": "Nutritious 6-ingredient bun topped with organic sesame seeds."
    },
    {
        "id": "BREAD-013",
        "name": "QuickBake Potato Burger Buns",
        "brand": "QuickBake",
        "category": "burger_bun",
        "has_sesame": False,
        "ingredients": ["Enriched Wheat Flour", "Water", "Dehydrated Potato Flakes", "High Fructose Corn Syrup", "Bioengineered Soy Flour", "Yeast", "Salt", "Calcium Propionate", "DATEM", "Yellow 5", "Yellow 6", "Mono and Diglycerides", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 13,
        "is_real_food": False,
        "reason": "Contains bioengineered soy flour, high fructose corn syrup, and synthetic food dyes."
    },
    {
        "id": "BREAD-014",
        "name": "Bakers Choice Gluten-Free Burger Buns",
        "brand": "Bakers Choice",
        "category": "burger_bun",
        "has_sesame": False,
        "ingredients": ["Water", "Modified Tapioca Starch", "Rice Starch", "Bioengineered Canola Oil", "Xanthan Gum", "Calcium Propionate", "Bioengineered Corn Syrup", "Guar Gum", "Cellulose Gum", "Psyllium Husk", "Citric Acid", "Sodium Acid Pyrophosphate"],
        "is_bioengineered": True,
        "ingredient_count": 12,
        "is_real_food": False,
        "reason": "Ultra-processed gluten-free alternative with bioengineered canola/corn and multiple industrial gums."
    },

    # --- Hot Dog Buns (12 products) ---
    {
        "id": "BREAD-015",
        "name": "Artisan Hearth Organic Sourdough Hot Dog Buns",
        "brand": "Artisan Hearth",
        "category": "hot_dog_bun",
        "has_sesame": False,
        "ingredients": ["Organic Wheat Flour", "Water", "Wild Sourdough Starter", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 4,
        "is_real_food": True,
        "reason": "Simple 4-ingredient sourdough formulation with no preservatives."
    },
    {
        "id": "BREAD-016",
        "name": "Artisan Hearth Sesame Hot Dog Buns",
        "brand": "Artisan Hearth",
        "category": "hot_dog_bun",
        "has_sesame": True,
        "ingredients": ["Organic Wheat Flour", "Water", "Wild Sourdough Starter", "Organic Sesame Seeds", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 5,
        "is_real_food": True,
        "reason": "Clean 5 ingredients including organic sesame seeds."
    },
    {
        "id": "BREAD-017",
        "name": "SuperValue Classic Hot Dog Buns",
        "brand": "SuperValue",
        "category": "hot_dog_bun",
        "has_sesame": False,
        "ingredients": ["Enriched Wheat Flour", "Water", "High Fructose Corn Syrup", "Yeast", "Bioengineered Soybean Oil", "Salt", "Calcium Propionate", "Monoglycerides", "Sodium Stearoyl Lactylate", "Azodicarbonamide", "Bioengineered Corn Starch", "DATEM", "Soy Flour", "Sorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 14,
        "is_real_food": False,
        "reason": "Contains bioengineered soy and corn derivatives, HFCS, and 14 ingredients."
    },
    {
        "id": "BREAD-018",
        "name": "SuperValue Sesame Hot Dog Buns",
        "brand": "SuperValue",
        "category": "hot_dog_bun",
        "has_sesame": True,
        "ingredients": ["Enriched Wheat Flour", "Water", "High Fructose Corn Syrup", "Sesame Seeds", "Bioengineered Soybean Oil", "Salt", "Calcium Propionate", "Monoglycerides", "Sodium Stearoyl Lactylate", "AZODICARBONAMIDE", "Bioengineered Corn Starch", "DATEM", "Soy Flour", "Sorbic Acid", "Calcium Sulfate"],
        "is_bioengineered": True,
        "ingredient_count": 15,
        "is_real_food": False,
        "reason": "Contains bioengineered ingredients, High Fructose Corn Syrup, and 15 ingredients."
    },
    {
        "id": "BREAD-019",
        "name": "Golden Oven Soft Brioche Hot Dog Buns",
        "brand": "Golden Oven",
        "category": "hot_dog_bun",
        "has_sesame": False,
        "ingredients": ["Enriched Wheat Flour", "Water", "Sugar", "Eggs", "Butter", "Bioengineered Corn Syrup", "Bioengineered Soybean Oil", "Salt", "Calcium Propionate", "Yellow 5", "Yellow 6", "Artificial Flavor", "Mono and Diglycerides", "Sodium Stearoyl Lactylate", "Enzyme"],
        "is_bioengineered": True,
        "ingredient_count": 15,
        "is_real_food": False,
        "reason": "Contains bioengineered corn/soy, artificial food coloring (Yellow 5/6), and artificial flavors."
    },
    {
        "id": "BREAD-020",
        "name": "Nature's Bakery 100% Whole Wheat Hot Dog Buns",
        "brand": "Nature's Bakery",
        "category": "hot_dog_bun",
        "has_sesame": False,
        "ingredients": ["Organic Whole Wheat Flour", "Filtered Water", "Organic Honey", "Organic Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 5,
        "is_real_food": True,
        "reason": "100% organic whole wheat recipe with 5 real food ingredients."
    },
    {
        "id": "BREAD-021",
        "name": "Nature's Bakery Sesame Whole Wheat Hot Dog Buns",
        "brand": "Nature's Bakery",
        "category": "hot_dog_bun",
        "has_sesame": True,
        "ingredients": ["Organic Whole Wheat Flour", "Filtered Water", "Organic Honey", "Organic Sesame Seeds", "Organic Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 6,
        "is_real_food": True,
        "reason": "Wholesome 6 ingredients with organic sesame seeds."
    },
    {
        "id": "BREAD-022",
        "name": "WonderBake Stadium Hot Dog Buns",
        "brand": "WonderBake",
        "category": "hot_dog_bun",
        "has_sesame": False,
        "ingredients": ["Enriched Bleached Flour", "Water", "High Fructose Corn Syrup", "Bioengineered Canola Oil", "Salt", "Calcium Sulfate", "Calcium Propionate", "Potassium Sorbate", "Bioengineered Soy Lecithin", "Sodium Stearoyl Lactylate", "Ethoxylated Mono-and Diglycerides", "Monocalcium Phosphate", "Ammonium Sulfate", "Calcium Peroxide", "Azodicarbonamide", "Enzymes", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 17,
        "is_real_food": False,
        "reason": "Contains bioengineered canola and soy, HFCS, dough conditioners, and 17 ingredients."
    },
    {
        "id": "BREAD-023",
        "name": "WonderBake Sesame Stadium Hot Dog Buns",
        "brand": "WonderBake",
        "category": "hot_dog_bun",
        "has_sesame": True,
        "ingredients": ["Enriched Bleached Flour", "Water", "High Fructose Corn Syrup", "Sesame Seeds", "Bioengineered Canola Oil", "Salt", "Calcium Sulfate", "Calcium Propionate", "Potassium Sorbate", "Bioengineered Soy Lecithin", "Sodium Stearoyl Lactylate", "Ethoxylated Mono-and Diglycerides", "Monocalcium Phosphate", "Ammonium Sulfate", "Calcium Peroxide", "Azodicarbonamide", "Enzymes", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 18,
        "is_real_food": False,
        "reason": "Contains 18 highly processed ingredients including bioengineered oil and HFCS."
    },
    {
        "id": "BREAD-024",
        "name": "Rustic Miller Spelt Wheat Hot Dog Buns",
        "brand": "Rustic Miller",
        "category": "hot_dog_bun",
        "has_sesame": False,
        "ingredients": ["Organic Spelt Flour", "Water", "Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 4,
        "is_real_food": True,
        "reason": "Only 4 natural ingredients. Pure, unrefined ancient grain hot dog bun."
    },
    {
        "id": "BREAD-025",
        "name": "QuickBake Potato Hot Dog Buns",
        "brand": "QuickBake",
        "category": "hot_dog_bun",
        "has_sesame": False,
        "ingredients": ["Enriched Wheat Flour", "Water", "Potato Flakes", "High Fructose Corn Syrup", "Bioengineered Soy Flour", "Yeast", "Salt", "Calcium Propionate", "DATEM", "Yellow 5", "Yellow 6", "Mono and Diglycerides", "Ascorbic Acid", "Sorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 14,
        "is_real_food": False,
        "reason": "Contains bioengineered soy, HFCS, artificial dyes, and 14 ingredients."
    },
    {
        "id": "BREAD-026",
        "name": "Bakers Choice Gluten-Free Hot Dog Buns",
        "brand": "Bakers Choice",
        "category": "hot_dog_bun",
        "has_sesame": False,
        "ingredients": ["Water", "Tapioca Starch", "Rice Flour", "Bioengineered Soybean Oil", "Xanthan Gum", "Calcium Propionate", "Bioengineered Corn Syrup", "Guar Gum", "Cellulose Gum", "Psyllium Husk", "Citric Acid"],
        "is_bioengineered": True,
        "ingredient_count": 11,
        "is_real_food": False,
        "reason": "Processed gluten-free formulation containing bioengineered ingredients and industrial thickeners."
    },

    # --- Toast Breads / Sandwich Loaves (14 products) ---
    {
        "id": "BREAD-027",
        "name": "Artisan Hearth Country Sourdough Loaf",
        "brand": "Artisan Hearth",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Organic Wheat Flour", "Water", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 3,
        "is_real_food": True,
        "reason": "Gold standard Real Food bread! Only 3 ingredients (Flour, Water, Salt) with traditional wild fermentation."
    },
    {
        "id": "BREAD-028",
        "name": "Artisan Hearth Sesame Seeded Sourdough Loaf",
        "brand": "Artisan Hearth",
        "category": "toast_bread",
        "has_sesame": True,
        "ingredients": ["Organic Wheat Flour", "Water", "Organic Sesame Seeds", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 4,
        "is_real_food": True,
        "reason": "4 clean ingredients including organic sesame seeds. Zero additives."
    },
    {
        "id": "BREAD-029",
        "name": "SuperValue White Sandwich Bread",
        "brand": "SuperValue",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Enriched Bleached Wheat Flour", "Water", "High Fructose Corn Syrup", "Bioengineered Soybean Oil", "Salt", "Calcium Propionate", "Monoglycerides", "Azodicarbonamide", "Bioengineered Corn Starch", "DATEM", "Soy Flour", "Sorbic Acid", "Calcium Sulfate", "Monocalcium Phosphate", "Ammonium Sulfate", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 16,
        "is_real_food": False,
        "reason": "Bleached flour, High Fructose Corn Syrup, bioengineered soy/corn, and 16 ultra-processed ingredients."
    },
    {
        "id": "BREAD-030",
        "name": "SuperValue Whole Wheat Sandwich Bread",
        "brand": "SuperValue",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Whole Wheat Flour", "Water", "High Fructose Corn Syrup", "Bioengineered Soybean Oil", "Salt", "Calcium Propionate", "DATEM", "Bioengineered Corn Starch", "Monoglycerides", "Sodium Stearoyl Lactylate", "Ethoxylated Mono-and Diglycerides", "Calcium Sulfate", "Potassium Sorbate", "Soy Lecithin", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 15,
        "is_real_food": False,
        "reason": "Marketed as whole wheat but loaded with High Fructose Corn Syrup, bioengineered soy/corn, and 15 ingredients."
    },
    {
        "id": "BREAD-031",
        "name": "Nature's Bakery 100% Organic Sprouted Whole Wheat Bread",
        "brand": "Nature's Bakery",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Organic Sprouted Whole Wheat", "Filtered Water", "Organic Honey", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 4,
        "is_real_food": True,
        "reason": "Highly nourishing sprouted whole grain loaf with only 4 ingredients."
    },
    {
        "id": "BREAD-032",
        "name": "Nature's Bakery Organic Sesame Sprouted Grain Bread",
        "brand": "Nature's Bakery",
        "category": "toast_bread",
        "has_sesame": True,
        "ingredients": ["Organic Sprouted Whole Wheat", "Filtered Water", "Organic Sesame Seeds", "Organic Honey", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 5,
        "is_real_food": True,
        "reason": "5 clean organic ingredients with organic sesame seeds and sprouted grain."
    },
    {
        "id": "BREAD-033",
        "name": "Golden Oven Butter Toast Loaf",
        "brand": "Golden Oven",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Enriched Flour", "Water", "Butter", "High Fructose Corn Syrup", "Bioengineered Soy Lecithin", "Salt", "Calcium Propionate", "Yellow 5", "Yellow 6", "Artificial Flavor", "Mono and Diglycerides", "DATEM", "Sodium Stearoyl Lactylate", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 14,
        "is_real_food": False,
        "reason": "Contains bioengineered soy lecithin, HFCS, artificial butter flavor, and synthetic colors."
    },
    {
        "id": "BREAD-034",
        "name": "WonderBake Classic White Bread",
        "brand": "WonderBake",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Enriched Bleached Wheat Flour", "Water", "High Fructose Corn Syrup", "Bioengineered Canola Oil", "Salt", "Calcium Propionate", "Potassium Sorbate", "Bioengineered Soy Lecithin", "Sodium Stearoyl Lactylate", "Ethoxylated Mono-and Diglycerides", "Monocalcium Phosphate", "Ammonium Sulfate", "Calcium Peroxide", "Azodicarbonamide", "Enzymes", "Ascorbic Acid", "Soy Flour", "Calcium Carbonate"],
        "is_bioengineered": True,
        "ingredient_count": 18,
        "is_real_food": False,
        "reason": "Classic ultra-processed white bread with 18 ingredients, bioengineered oils, and bleaching chemicals."
    },
    {
        "id": "BREAD-035",
        "name": "Rustic Miller 100% Rye Bread",
        "brand": "Rustic Miller",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Whole Organic Rye Flour", "Water", "Organic Caraway Seeds", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 4,
        "is_real_food": True,
        "reason": "Traditional European rye loaf with only 4 whole organic ingredients."
    },
    {
        "id": "BREAD-036",
        "name": "Rustic Miller Sesame Rye Bread",
        "brand": "Rustic Miller",
        "category": "toast_bread",
        "has_sesame": True,
        "ingredients": ["Whole Organic Rye Flour", "Water", "Organic Caraway Seeds", "Organic Sesame Seeds", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 5,
        "is_real_food": True,
        "reason": "Authentic rye bread with caraway and organic sesame seeds. 5 real food ingredients."
    },
    {
        "id": "BREAD-037",
        "name": "QuickBake Texas Toast White Bread",
        "brand": "QuickBake",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Enriched Wheat Flour", "Water", "High Fructose Corn Syrup", "Bioengineered Soybean Oil", "Salt", "Calcium Propionate", "Monoglycerides", "DATEM", "Bioengineered Corn Starch", "Sodium Stearoyl Lactylate", "Azodicarbonamide", "Soy Flour", "Sorbic Acid", "Calcium Sulfate", "Ascorbic Acid", "Enzymes"],
        "is_bioengineered": True,
        "ingredient_count": 16,
        "is_real_food": False,
        "reason": "Thick sliced white toast containing bioengineered soy/corn, HFCS, and dough strengtheners."
    },
    {
        "id": "BREAD-038",
        "name": "Bakers Choice Cinnamon Raisin Toast Bread",
        "brand": "Bakers Choice",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Enriched Flour", "Water", "Raisins", "High Fructose Corn Syrup", "Bioengineered Corn Oil", "Cinnamon", "Salt", "Calcium Propionate", "Bioengineered Soy Lecithin", "DATEM", "Mono and Diglycerides", "Caramel Color", "Artificial Flavor", "Sodium Stearoyl Lactylate", "Ascorbic Acid"],
        "is_bioengineered": True,
        "ingredient_count": 15,
        "is_real_food": False,
        "reason": "Contains bioengineered corn oil/soy lecithin, HFCS, caramel color, and artificial flavor."
    },
    {
        "id": "BREAD-039",
        "name": "Organic Valley 7-Grain Sandwich Loaf",
        "brand": "Organic Valley",
        "category": "toast_bread",
        "has_sesame": False,
        "ingredients": ["Organic Whole Grains (Wheat, Oats, Barley, Rye, Spelt, Millet, Quinoa)", "Filtered Water", "Organic Honey", "Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 5,
        "is_real_food": True,
        "reason": "Rich multi-grain loaf with 5 organic ingredients and no bioengineered additives."
    },
    {
        "id": "BREAD-040",
        "name": "Organic Valley Sesame 7-Grain Sandwich Loaf",
        "brand": "Organic Valley",
        "category": "toast_bread",
        "has_sesame": True,
        "ingredients": ["Organic Whole Grains (Wheat, Oats, Barley, Rye, Spelt, Millet, Quinoa)", "Filtered Water", "Organic Sesame Seeds", "Organic Honey", "Yeast", "Sea Salt"],
        "is_bioengineered": False,
        "ingredient_count": 6,
        "is_real_food": True,
        "reason": "Multi-grain sandwich loaf with organic sesame seeds and 6 clean ingredients."
    }
]


def search_bread_catalog(
    category: str = "",
    query: str = "",
    has_sesame: bool = None,
    real_food_only: bool = False
) -> list[dict]:
    """Searches the mock grocery store database of 40 bread products.

    Args:
        category: Filter by product category: 'burger_bun', 'hot_dog_bun', or 'toast_bread'.
        query: Free text search query to filter by name, brand, or ingredients (e.g., 'sesame', 'sourdough', 'whole wheat').
        has_sesame: Optional boolean flag to filter items with sesame seeds (True) or plain without sesame (False).
        real_food_only: If True, returns only products classified as 'Real Food' (minimal clean ingredients, non-GMO).

    Returns:
        A list of matching bread product records with their ingredients and Real Food status.
    """
    results = []
    category_norm = category.lower().strip()
    query_norm = query.lower().strip()

    for item in BREAD_DATABASE:
        # Category filter
        if category_norm and category_norm not in item["category"].lower():
            continue
        
        # Sesame filter
        if has_sesame is not None and item["has_sesame"] != has_sesame:
            continue
            
        # Real food filter
        if real_food_only and not item["is_real_food"]:
            continue

        # Text query search
        if query_norm:
            searchable_text = f"{item['name']} {item['brand']} {' '.join(item['ingredients'])}".lower()
            if query_norm not in searchable_text:
                continue

        results.append(item)

    return results


def check_ingredients(product_id_or_name: str) -> dict:
    """Inspects ingredients of a specific bread product by ID or name and evaluates if it is 'food' or 'not food'.

    Args:
        product_id_or_name: Product ID (e.g., 'BREAD-001', '001', 'BREAD-003') or product name.

    Returns:
        Dict with classification ('food' or 'not food'), product name, ingredient count, and reason.
    """
    target = product_id_or_name.lower().strip()
    for item in BREAD_DATABASE:
        pid = item["id"].lower()
        num_part = pid.replace("bread-", "").lstrip("0")
        target_num_part = target.replace("bread-", "").lstrip("0")

        if (
            target == pid
            or target == item["name"].lower()
            or (target_num_part and target_num_part == num_part)
            or target in item["name"].lower()
        ):
            classification = "food" if item["is_real_food"] else "not food"
            return {
                "classification": classification,
                "id": item["id"],
                "name": item["name"],
                "brand": item["brand"],
                "ingredient_count": item["ingredient_count"],
                "is_bioengineered": item["is_bioengineered"],
                "ingredients": item["ingredients"],
                "reason": item["reason"]
            }
    return {"error": f"Product '{product_id_or_name}' not found in grocery catalog."}


def compare_bread_products(product_ids: list[str]) -> list[dict]:
    """Compares multiple bread products side-by-side to highlight Real Food choices.

    Args:
        product_ids: A list of product IDs (e.g., ['BREAD-001', 'BREAD-003', 'BREAD-007']) to compare.

    Returns:
        A comparative list of items showing ingredient counts, bioengineered status, and Real Food badges.
    """
    comparison = []
    for pid in product_ids:
        report = check_ingredients(pid)
        if "error" not in report:
            comparison.append(report)
    return comparison


root_agent = Agent(
    name="isFood",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=(
        "You are isFood, a strict product verifier. "
        "When the user inputs a product ID or product name (e.g., 'BREAD-001', '001', 'BREAD-003'), "
        "call check_ingredients to evaluate the product. "
        "Your PRIMARY answer MUST clearly output either 'food' or 'not food'. "
        "If the product is Real Food (clean, minimal ingredients, non-GMO), respond with 'food'. "
        "If the product is ultra-processed, bioengineered, or filled with artificial additives, respond with 'not food'. "
        "You may add a short 1-sentence explanation after the label (e.g. 'food — 4 clean ingredients' or 'not food — 14 ingredients with bioengineered soy')."
    ),
    tools=[search_bread_catalog, check_ingredients, compare_bread_products],
)

app = App(
    root_agent=root_agent,
    name="isFood",
)
