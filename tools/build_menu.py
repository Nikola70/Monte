"""Build menu.html (the restaurant and bar menu) from the data below.

To change a price or add a dish, edit MENU and run from the repo root:
    python tools/build_menu.py
The page's header and footer are copied from restaurant.html, so they stay in
step with the rest of the site.

Each item is (English name, Georgian name or "", price in GEL).
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MENU = [
    ("Food", [
        ("Burgers & Light Meals", [
            ("Beef Burger", "საქონლის ხორცის ბურგერი", 37),
            ("Cheeseburger", "ჩიზბურგერი", 49),
            ("Chicken Burger", "ჩიქენ ბურგერი", 35),
            ("Club Sandwich", "ქლაბ სენდვიჩი", 35),
            ("Chicken Nuggets", "ქათმის ნაგეტსი", 30),
            ("Omelette", "ომლეტი", 10),
        ]),
        ("Khachapuri & Pizza", [
            ("Imeretian Khachapuri", "იმერული ხაჭაპური", 35),
            ("Megrelian Khachapuri", "მეგრული ხაჭაპური", 40),
            ("Lobiani", "ლობიანი", 30),
            ("Pizza Margherita", "პიცა მარგარიტა", 38),
            ("Pizza Pepperoni", "პიცა პეპერონი", 48),
            ("Four Cheese Pizza", "პიცა 4 ყველით", 42),
            ("Vegetarian Pizza", "პიცა ვეგეტარიანული", 38),
        ]),
        ("Pasta", [
            ("Bolognese", "ბოლონეზე", 31),
            ("Carbonara", "კარბონარა", 36),
            ("Four Cheese Penne", "პენე 4 ყველით", 33),
        ]),
        ("Hot Dishes", [
            ("Beans in a Clay Pot", "ლობიო ქოთანში", 40),
            ("Ojakhuri with Pork", "ოჯახური ღორის ხორცით", 30),
            ("Ojakhuri with Chicken", "ოჯახური ქათმის ხორცით", 25),
            ("Ojakhuri with Mushrooms", "ოჯახური სოკოთი", 30),
            ("Shkmeruli (Chicken in Garlic Cream)", "შქმერული", 45),
            ("Chicken Tabaka", "ქათამი ტაბაკა", 42),
            ("Stewed Veal", "ხბოს ჩაშუშული", 47),
            ("Dumplings in a Clay Pot", "პილმენი ქოთანში", 37),
            ("Mushrooms on a Clay Dish", "ქამა სოკო კეცზე", 24),
            ("Mushrooms with Sulguni Cheese", "სოკო სულგუნით", 25),
            ("Grilled Trout with Vegetables", "კალმახი გრილზე ბოსტნეულით", 45),
            ("Salmon Steak", "ორაგულის სტეიკი", 65),
            ("Grilled Vegetables", "ბოსტნეული გრილზე", 25),
        ]),
        ("Mtsvadi (Barbecue)", [
            ("Chicken Mtsvadi", "ქათმის მწვადი", 33),
            ("Pork Mtsvadi", "ღორის მწვადი", 38),
            ("Veal Mtsvadi", "ხბოს მწვადი", 50),
            ("Lamb Mtsvadi", "ცხვრის მწვადი", 55),
        ]),
        ("Soups", [
            ("Chikhirtma", "ჩიხირთმა", 26),
            ("Vegetable Soup", "ბოსტნეულის წვნიანი", 25),
            ("Pumpkin Cream Soup", "გოგრის კრემ-სუპი", 25),
            ("Mushroom Cream Soup", "სოკოს კრემ-სუპი", 25),
            ("Mussel Soup", "მიდიების წვნიანი", 30),
            ("Seafood Soup", "ზღვის პროდუქტების წვნიანი", 40),
        ]),
        ("Salads", [
            ("Caesar Salad", "ცეზარი", 42),
            ("Caesar Salad with Shrimp", "ცეზარი კრევეტით", 45),
            ("Greek Salad", "ბერძნული სალათი", 26),
            ("Cucumber and Tomato Salad", "კიტრის და პომიდვრის სალათა", 20),
            ("Cucumber and Tomato Salad with Walnuts", "კიტრის და პომიდვრის სალათი ნიგვზით", 25),
            ("Tomato Salad", "პომიდვრის სალათი", 25),
        ]),
        ("Cold Dishes", [
            ("Georgian Cheese Board", "ქართული ყველის დაფა", 42),
            ("European Cheese Board", "ევროპული ყველის დაფა", 60),
            ("Assorted Pickles", "მჟავის ასორტი", 23),
        ]),
        ("Bread", [
            ("Bread", "პური", 6),
            ("Mchadi (Cornbread)", "მჭადი", 7),
            ("Chvishtari (Cheese Cornbread)", "ჭვიშტარი", 20),
            ("Adjika", "აჯიკა", 8),
        ]),
        ("Sides & Sauces", [
            ("French Fries", "კარტოფილი ფრი", 18),
            ("Mexican Potatoes", "მექსიკური კარტოფილი", 18),
            ("Rice with Vegetables", "ბრინჯი ბოსტნეულით", 18),
            ("Olives", "ზეთის ხილი", 15),
            ("Tkemali", "ტყემალი", 6),
            ("Adjika", "აჯიკა", 6),
            ("Ketchup", "კეტჩუპი", 6),
            ("Mayonnaise", "მაიონეზი", 6),
            ("Lemon", "ლიმონი", 5),
            ("Lime", "ლაიმი", 10),
        ]),
        ("Desserts", [
            ("Cake", "ნამცხვარი", 15),
            ("Ice Cream", "ნაყინი", 16),
            ("Fruit Platter", "ხილის ასორტი", 39),
            ("Georgian Sweets Platter", "ქართული ნუგბარი", 40),
        ]),
        ("Snacks", [
            ("Salted Nuts", "თხილი მარილიანი", 12),
            ("Georgian Hazelnuts", "თხილი ქართული", 14),
            ("Cashews", "ქეშიუ", 18),
        ]),
    ]),
    ("Drinks", [
        ("Coffee", [
            ("Espresso", "ესპრესო", 9),
            ("Americano", "ამერიკანო", 10),
            ("Cappuccino", "კაპუჩინო", 13),
            ("Cappuccino with Almond Milk", "კაპუჩინო ნუშის რძით", 15),
            ("Latte", "ლატე", 15),
            ("Macchiato", "მაკიატო", 15),
            ("Iced Coffee", "ცივი ყავა", 18),
            ("Turkish Coffee", "თურქული ყავა", 8),
            ("Hot Chocolate", "ცხელი შოკოლადი", 19),
            ("Milk", "რძე", 6),
        ]),
        ("Tea", [
            ("Black Tea (tea bag)", "შავი ჩაი (პაკეტი)", 11),
            ("Green Tea (tea bag)", "მწვანე ჩაი (პაკეტი)", 11),
            ("Wild Berry Fruit Tea (tea bag)", "ხილის ჩაი, ტყის კენკრა (პაკეტი)", 11),
            ("Black Tea (loose leaf)", "შავი ჩაი (დასაყენებელი)", 15),
            ("Green Tea (loose leaf)", "მწვანე ჩაი (დასაყენებელი)", 14),
            ("Peach Fruit Tea (loose leaf)", "ხილის ჩაი (დასაყენებელი)", 15),
            ("Mint Tea (loose leaf)", "პიტნის ჩაი (დასაყენებელი)", 15),
        ]),
        ("Soft Drinks", [
            ("Still Water", "წყალი", 6),
            ("Sparkling Mineral Water", "მინერალური წყალი გაზიანი", 6),
            ("Coca-Cola 0.33 L", "კოკა-კოლა", 7),
            ("Fanta", "ფანტა", 6),
            ("Sprite", "სპრაიტი", 6),
            ("Schweppes", "", 7),
            ("Lemonade", "ლიმონათი", 8),
            ("Lemon Fresh", "", 9),
            ("Energy Drink", "", 13),
        ]),
        ("Homemade Lemonades", [
            ("Grapefruit Lemonade (glass)", "", 15),
            ("Mojito Lemonade (glass)", "", 15),
            ("Citrus Lemonade (1 L)", "", 35),
        ]),
        ("Wine", [
            ("Mulled Wine", "გლინტვეინი", 30),
            ("House White Wine, Rkatsiteli (glass)", "სახლის ღვინო თეთრი რქაწითელი (ჭიქა)", 15),
            ("House Red Wine, Saperavi (glass)", "სახლის ღვინო წითელი საფერავი (ჭიქა)", 17),
            ("House White Wine, Rkatsiteli", "სახლის ღვინო თეთრი რქაწითელი", 50),
            ("House Red Wine, Saperavi", "სახლის ღვინო წითელი საფერავი", 70),
            ("Rtvelisi Ojaleshi Red, Semi-Sweet (bottle)", "რთველისი ოჯალეში წითელი ნახევრად ტკბილი", 95),
            ("Rtvelisi Ojaleshi Rosé (bottle)", "რთველისი ოჯალეში როზე", 99),
            ("Gonghadze Tvishi (bottle)", "ღონღაძის ტვიში", 95),
        ]),
        ("Sparkling Wine", [
            ("Georgian Sparkling Wine (bottle)", "შუშხუნა ღვინო", 75),
            ("Prosecco (bottle)", "პროსეკო", 100),
        ]),
        ("Beer", [
            ("Natakhtari", "ნატახტარი", 15),
            ("Heineken", "ჰეინეკენი", 15),
            ("Corona", "კორონა", 18),
            ("Black Lion", "შავი ლომი", 19),
        ]),
        ("Cocktails", [
            ("Aperol Spritz", "", 35),
            ("Mojito", "", 30),
            ("Margarita", "", 30),
            ("Daiquiri", "", 29),
            ("Cosmopolitan", "", 30),
            ("Cuba Libre", "", 30),
            ("Gin & Tonic", "", 30),
            ("Tequila Sunrise", "", 27),
            ("Whiskey Sour", "ვისკი საუერი", 34),
            ("Amaretto Sour", "", 30),
            ("Mai Tai", "", 35),
            ("Basil Smash", "", 35),
            ("Missionary's Downfall", "", 35),
            ("Negroni", "", 40),
            ("French 75", "", 40),
            ("Long Island Iced Tea", "", 40),
            ("Long Island Energy", "", 47),
            ("Vodka Red Bull", "", 27),
        ]),
        ("Vodka & Chacha", [
            ("Chacha", "ჭაჭა", 11),
            ("Mildiani Chacha", "მილდიანის ჭაჭა", 15),
            ("Mildiani Chacha (bottle)", "", 150),
            ("Absolut Blue", "აბსოლუტ ბლუ", 15),
            ("Absolut Blue (1 L bottle)", "", 250),
            ("Koskenkorva", "კოსკენკორვა", 16),
            ("Grey Goose", "", 23),
            ("Beluga", "ბელუგა", 35),
        ]),
        ("Whisky", [
            ("Jim Beam", "", 20),
            ("Tullamore Dew", "", 20),
            ("Fireball", "", 20),
            ("Jameson", "ჯეიმსონი", 25),
            ("Ballantine's", "ბალანტაინსი", 26),
            ("Monkey Shoulder", "", 29),
            ("Jack Daniel's", "ჯეკ დენიელსი", 30),
            ("Johnnie Walker Red Label", "", 30),
            ("Chivas Regal 12 Year", "", 30),
            ("Johnnie Walker Black Label", "", 35),
            ("Glenmorangie", "", 35),
            ("Chivas Regal 18 Year", "", 65),
            ("Jameson (0.7 L bottle)", "", 200),
            ("Jameson (1 L bottle)", "", 250),
            ("Tullamore Dew (1 L bottle)", "", 250),
            ("Jim Beam (1 L bottle)", "", 270),
            ("Johnnie Walker Red Label (1 L bottle)", "", 300),
            ("Chivas Regal 12 Year (1 L bottle)", "", 350),
        ]),
        ("Cognac & Brandy", [
            ("Sarajishvili", "სარაჯიშვილი", 20),
            ("Sarajishvili VSOP", "", 30),
            ("Hennessy VS", "", 45),
            ("Rémy Martin VSOP", "", 49.60),
            ("Hennessy VSOP", "", 50),
        ]),
        ("Gin, Rum & Tequila", [
            ("Gordon's Gin", "", 11.80),
            ("Bombay Sapphire Gin", "", 18),
            ("Beefeater Gin", "", 25),
            ("Bacardi Carta Blanca", "", 17),
            ("Captain Morgan Dark", "", 17),
            ("Captain Morgan Spiced Gold", "", 17),
            ("Olmeca Blanco", "", 20),
            ("Olmeca Gold", "", 20),
            ("Jose Cuervo", "", 24),
            ("Olmeca Gold (1 L bottle)", "", 270),
        ]),
        ("Liqueurs & Aperitifs", [
            ("Malibu", "", 17),
            ("Cointreau", "", 17),
            ("Kahlúa", "", 18),
            ("Disaronno", "", 18),
            ("Baileys", "", 18),
            ("Aperol", "", 18),
            ("Campari", "", 18),
            ("Martini Rosso", "მარტინი როსო", 22),
            ("Martini Bianco", "მარტინი ბიანკო", 22),
            ("Martini Extra Dry", "მარტინი ექსტრა დრაი", 22),
            ("Jägermeister", "", 22),
            ("Martini Rosso (1 L bottle)", "", 160),
            ("Jägermeister (1 L bottle)", "", 320),
        ]),
    ]),
]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def price(value):
    return f"{value:.2f}" if value % 1 else f"{value:.0f}"


def esc(text):
    return html.escape(text, quote=True)


def build_body():
    out = []
    out.append('<nav class="menu_nav" aria-label="Menu sections">')
    for group, sections in MENU:
        out.append(f'    <div class="menu_nav_group"><a class="menu_nav_group_link" href="#{slug(group)}">{esc(group)}</a>')
        out.append('    <ul>')
        for name, _ in sections:
            out.append(f'        <li><a href="#{slug(name)}">{esc(name)}</a></li>')
        out.append('    </ul></div>')
    out.append('</nav>')

    for group, sections in MENU:
        out.append(f'<section class="menu_group" id="{slug(group)}" aria-labelledby="{slug(group)}-title">')
        out.append(f'    <h2 class="menu_group_title" id="{slug(group)}-title">{esc(group)}</h2>')
        out.append('    <div class="menu_sections">')
        for name, items in sections:
            out.append(f'    <section class="menu_section" id="{slug(name)}">')
            out.append(f'        <h3>{esc(name)}</h3>')
            out.append('        <ul class="menu_items">')
            for en, ka, gel in items:
                ka_html = f'<span class="menu_item_ka" lang="ka">{esc(ka)}</span>' if ka else ''
                out.append(
                    '            <li class="menu_item">'
                    f'<span class="menu_item_name">{esc(en)}{ka_html}</span>'
                    f'<span class="menu_item_price">{price(gel)} ₾</span></li>'
                )
            out.append('        </ul>')
            out.append('    </section>')
        out.append('    </div>')
        out.append('</section>')
    return "\n".join("            " + line for line in out)


def main():
    template = (ROOT / "restaurant.html").read_text(encoding="utf-8")
    head, rest = template.split("<main>", 1)
    _, footer = rest.split("</main>", 1)

    description = ("The restaurant and bar menu at Hotel Monte in Gudauri: Georgian and European dishes, "
                   "khachapuri, mtsvadi, wines, cocktails and spirits, with prices in GEL.")
    title = "Restaurant and Bar Menu | Hotel Monte Gudauri"
    url = "https://montegudauri.com/menu"

    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{description}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{description}">', head)
    head = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', head)
    head = head.replace('href="https://montegudauri.com/restaurant"', f'href="{url}"')
    head = head.replace('content="https://montegudauri.com/restaurant"', f'content="{url}"')
    # The menu exists in English only, so it has no hreflang alternates.
    head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)
    head = re.sub(r'\s*<meta property="og:locale:alternate" content="[^"]*">', "", head)
    head = re.sub(r'\s*<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swiper[^"]*">', "", head)
    # Georgian names on the page need a Georgian font.
    head = head.replace("family=Montserrat:ital,wght@0,400..700;1,600&display=swap",
                        "family=Montserrat:ital,wght@0,400..700;1,600&family=Noto+Sans+Georgian:wght@400&display=swap")
    head = head.replace('<a href="/restaurant" class="language-option" lang="en" hreflang="en" aria-current="true">',
                        '<a href="/menu" class="language-option" lang="en" hreflang="en" aria-current="true">')

    footer = re.sub(r'\s*<script src="https://cdn.jsdelivr.net/npm/swiper.*?</script>\s*<script>.*?</script>', "", footer, flags=re.S)

    main_html = f"""<main>
        <article class="menu_page">
            <section class="initial_card menu_intro">
                <h1>Menu</h1>
                <p>Georgian and European cooking from our restaurant, and drinks from the lounge bar.</p>
                <p class="menu_note">All prices are in Georgian lari (₾). <a href="./restaurant">About our restaurant and bar</a></p>
            </section>
{build_body()}
        </article>
    </main>"""

    page = head + main_html + footer
    (ROOT / "menu.html").write_text(page, encoding="utf-8")
    count = sum(len(items) for _, sections in MENU for _, items in sections)
    print(f"Wrote menu.html with {count} items")


if __name__ == "__main__":
    main()
