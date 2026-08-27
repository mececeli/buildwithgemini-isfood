# My agent: isFood

One-liner: A conversational agent that helps grocery shoppers determine if packaged products are "Real Food" or ultra-processed "Not Food" by analyzing ingredient lists and brand options.

Tool coverage:
- Memory: Remembers user dietary preferences, avoided ingredients (e.g. bioengineered GMOs, artificial additives, seed oils), and past scanned products / shopping lists.
- Tools: `check_ingredients` (parses ingredient list for bioengineered markers and additives), `search_bread_catalog` (searches mock store inventory of 40 bread items), `compare_brands` (compares multiple product options side-by-side), and `save_to_shopping_list`.
- Catalog/UI: Mock grocery catalog of 40 bread products (burger buns, hot dog buns, sandwich toast breads, sesame vs plain, clean 4-ingredient loaves vs 20-ingredient bioengineered items) rendered as comparison tables and product cards displaying "Real Food" vs "Not Food" badges.
- Image gen: Generates clean, healthy product visual badges and dish representations.
- Sandbox: Computes ingredient complexity score (ratio of ingredient count vs expected minimal ingredients for that food category).

Mock Data Scope:
- 40 bread products across subcategories:
  - Burger Buns (plain, sesame, brioche)
  - Hot Dog Buns (classic, potato, whole wheat)
  - Sandwich Toast Breads (sourdough, white, multi-grain)
- Ingredient variation: 10-15 "Real Food" items (3-5 ingredients) vs 25-30 "Not Food" items (contains bioengineered soy/corn, preservatives, emulsifiers).

Core rails (everyone): memory, tools, eval, deploy, frontend
My stretch menu (pick later): A2UI (product cards & comparison tables), Image Gen (food badges), Sandbox (ingredient complexity math)
First eval question: "I want to buy burger buns at Walmart. Show me the available options and label which ones are Real Food vs Not Food based on their ingredients."
