"""Build the restaurant and bar menu pages: menu.html, ka/menu.html and ru/menu.html.

To change a price or add a dish, edit MENU and run from the repo root:
    python tools/build_menu.py
Each page's header and footer are copied from that language's restaurant.html,
so they stay in step with the rest of the site.

Each item is (English, Georgian, Russian, price in GEL).
A wine item's price is (per glass, per bottle); use None where there is no such price.
An item can end with a note shown under its name, as (English, Georgian, Russian).
Each section and group name is (English, Georgian, Russian).
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("en", "ka", "ru")

MENU = [
    (("Food", "კერძები", "Еда"), [
        (("Salads", "სალათები", "Салаты"), [
            ("Cucumber and Tomato Salad", "კიტრის და პომიდვრის სალათი", "Салат из огурцов и помидоров", 20, ("With walnuts: + 5 ₾", "ნიგვზით: + 5 ₾", "С грецкими орехами: + 5 ₾")),
            ("Greek Salad", "ბერძნული სალათი", "Греческий салат", 31),
            ("Caesar Salad with Chicken", "ცეზარი ქათმით", "Цезарь с курицей", 37),
            ("Caesar Salad with Shrimp", "ცეზარი კრევეტით", "Цезарь с креветками", 45),
            ("Warm Asian Beef Salad", "თბილი აზიური სალათი საქონლის ხორცით", "Тёплый салат с говядиной по-азиатски", 48),
        ]),
        (("Cold Dishes", "ცივი კერძები", "Холодные закуски"), [
            ("Georgian Pickle Platter", "ქართული მჟავეულის ასორტი", "Ассорти грузинских солений", 24),
            ("Georgian Cheese Board", "ქართული ყველის დაფა", "Ассорти грузинских сыров", 45),
            ("European Cheese Board", "ევროპული ყველის დაფა", "Ассорти европейских сыров", 56),
            ("Beef Tartare", "საქონლის ტარტარი", "Тартар из говядины", 49),
            ("Herring Tartare", "ტარტარის სილოტკა", "Тартар из сельди", 29),
        ]),
        (("Khachapuri & Pizza", "ხაჭაპური და პიცა", "Хачапури и пицца"), [
            ("Imeretian Khachapuri", "იმერული ხაჭაპური", "Имеретинский хачапури", 35),
            ("Megrelian Khachapuri", "მეგრული ხაჭაპური", "Мегрельский хачапури", 39),
            ("Lobiani", "ლობიანი", "Лобиани", 28),
            ("Pizza Margherita", "პიცა მარგარიტა", "Пицца Маргарита", 33),
            ("Pizza Pepperoni", "პიცა პეპერონი", "Пицца Пепперони", 42),
            ("Four Cheese Pizza", "პიცა 4 ყველით", "Пицца «Четыре сыра»", 45),
            ("Vegetarian Pizza", "პიცა ვეგეტარიანული", "Вегетарианская пицца", 38),
        ]),
        (("Bread", "პური", "Хлеб"), [
            ("Bread", "პური", "Хлеб", 6),
            ("Mchadi (Cornbread)", "მჭადი", "Мчади (кукурузная лепёшка)", 9),
            ("Chvishtari (Cheese Cornbread)", "ჭვიშტარი", "Чвиштари (кукурузная лепёшка с сыром)", 18),
        ]),
        (("Soups", "წვნიანები", "Супы"), [
            ("Chikhirtma", "ჩიხირთმა", "Чихиртма", 28),
            ("Homestyle Chicken Noodle Soup", "ქათმის წვნიანი ატრიით", "Домашний куриный суп с лапшой", 26),
            ("Vegetable Soup", "ბოსტნეულის წვნიანი", "Овощной суп", 25),
            ("Pumpkin Cream Soup", "გოგრის კრემ-სუპი", "Тыквенный крем-суп", 25),
            ("Mushroom Cream Soup", "სოკოს კრემ-სუპი", "Грибной крем-суп", 30),
            ("Mussel Soup", "მიდიების წვნიანი", "Суп из мидий", 30),
            ("Salmon Soup", "ორაგულის წვნიანი", "Суп из лосося", 40),
        ]),
        (("Hot Dishes", "ცხელი კერძები", "Горячие блюда"), [
            ("Filet Mignon Steak with Demi-Glace Sauce", "სტეიკი ფილე მინიონი დემიგლასის სოუსით", "Стейк филе-миньон с соусом демиглас", 95),
            ("Pork Steak with Red Wine Sauce", "ღორის სტეიკი წითელი ღვინის სოუსით", "Стейк из свинины в соусе из красного вина", 48),
            ("Monte Signature Pork Schnitzel", "შნიცელი „მონტე“ ღორის ხორცით", "Фирменный шницель «Монте» из свинины", 45),
            ("Shrimp in Wine Sauce", "კრევეტი ღვინის სოუსით", "Креветки в винном соусе", 59),
            ("Kharcho with Veal and Walnuts", "ხარჩო ხბოს ხორცით და ნიგვზით", "Харчо с телятиной и грецкими орехами", 48),
            ("Beans in a Clay Pot with Pickled Vegetables", "ლობიო ქოთანში მჟავით", "Лобио в горшочке с соленьями", 26),
            ("Ojakhuri with Pork", "ოჯახური ღორის ხორცით", "Оджахури со свининой", 35),
            ("Ojakhuri with Chicken", "ოჯახური ქათმის ხორცით", "Оджахури с курицей", 30),
            ("Ojakhuri with Mushrooms", "ოჯახური სოკოთი", "Оджахури с грибами", 30),
            ("Shkmeruli (Chicken in Garlic Cream)", "შქმერული", "Шкмерули (курица в сливочно-чесночном соусе)", 45),
            ("Chicken Tabaka – Pan-Pressed Crispy Chicken", "ქათამი ტაბაკა", "Цыплёнок табака — хрустящий, под прессом", 42),
            ("Stewed Veal", "ხბოს ჩაშუშული", "Тушёная телятина", 47),
            ("Dumplings in a Clay Pot", "პილმენი ქოთანში", "Пельмени в горшочке", 37),
            ("Mushrooms Baked on a Ketsi Clay Dish", "ქამა სოკო კეცზე", "Шампиньоны, запечённые на кеци", 24, ("With sulguni cheese: + 6 ₾", "სულგუნით: + 6 ₾", "С сулугуни: + 6 ₾")),
            ("Grilled Trout with Vegetables", "კალმახი გრილზე ბოსტნეულით", "Форель на гриле с овощами", 45),
            ("Salmon Steak", "ორაგულის სტეიკი", "Стейк из лосося", 80),
            ("Grilled Vegetables", "ბოსტნეული გრილზე", "Овощи на гриле", 25),
        ]),
        (("Mtsvadi (Barbecue)", "მწვადი", "Мцвади (шашлык)"), [
            ("Chicken Mtsvadi", "ქათმის მწვადი", "Мцвади из курицы", 33),
            ("Pork Mtsvadi", "ღორის მწვადი", "Мцвади из свинины", 38),
            ("Veal Mtsvadi", "ხბოს მწვადი", "Мцвади из телятины", 60),
            ("Lamb Mtsvadi", "ცხვრის მწვადი", "Мцвади из баранины", 65),
        ]),
        (("Pasta & Risotto", "პასტა და რიზოტო", "Паста и ризотто"), [
            ("Bolognese", "ბოლონეზე", "Болоньезе", 36),
            ("Carbonara", "კარბონარა", "Карбонара", 36),
            ("Four Cheese Penne", "პენე 4 ყველით", "Пенне «Четыре сыра»", 33),
            ("Risotto", "რიზოტო", "Ризотто", 39),
        ]),
        (("Burgers", "ბურგერები", "Бургеры"), [
            ("Beef Burger", "საქონლის ხორცის ბურგერი", "Бургер с говядиной", 45, ("Served with French fries and ketchup", "მიირთმევა კარტოფილი ფრით და კეტჩუპით", "Подаётся с картофелем фри и кетчупом")),
            ("Cheeseburger", "ჩიზბურგერი", "Чизбургер", 49, ("Served with French fries and ketchup", "მიირთმევა კარტოფილი ფრით და კეტჩუპით", "Подаётся с картофелем фри и кетчупом")),
            ("Chicken Burger", "ჩიქენ ბურგერი", "Бургер с курицей", 35, ("Served with French fries and ketchup", "მიირთმევა კარტოფილი ფრით და კეტჩუპით", "Подаётся с картофелем фри и кетчупом")),
            ("Club Sandwich", "ქლაბ სენდვიჩი", "Клаб-сэндвич", 33, ("Served with French fries and ketchup", "მიირთმევა კარტოფილი ფრით და კეტჩუპით", "Подаётся с картофелем фри и кетчупом")),
        ]),
        (("Sides & Sauces", "გარნირები და სოუსები", "Гарниры и соусы"), [
            ("French Fries", "კარტოფილი ფრი", "Картофель фри", 18),
            ("Mexican Potatoes", "მექსიკური კარტოფილი", "Картофель по-мексикански", 18),
            ("Rice with Vegetables", "ბრინჯი ბოსტნეულით", "Рис с овощами", 24),
            ("Chicken Nuggets", "ქათმის ნაგეტსი", "Куриные наггетсы", 22, ("Served with ketchup", "მიირთმევა კეტჩუპით", "Подаётся с кетчупом")),
            ("Olives", "ზეთისხილი", "Оливки", 15),
            ("Tkemali", "ტყემალი", "Ткемали", 6),
            ("Adjika", "აჯიკა", "Аджика", 6),
            ("Narsharab (Pomegranate Sauce)", "ნარშარაბის სოუსი", "Наршараб (гранатовый соус)", 4),
            ("Sriracha", "სრირაჩა", "Шрирача", 12),
            ("Ketchup", "კეტჩუპი", "Кетчуп", 6),
            ("Mayonnaise", "მაიონეზი", "Майонез", 6),
            ("Lemon", "ლიმონი", "Лимон", 5),
        ]),
        (("Desserts", "დესერტები", "Десерты"), [
            ("Honey Cake", "თაფლის ნამცხვარი", "Медовик", 15),
            ("Brownie with Ice Cream", "ბრაუნი ნაყინით", "Брауни с мороженым", 24),
            ("Tiramisu", "ტირამისუ", "Тирамису", 26),
            ("Cheesecake", "ჩიზქეიქი", "Чизкейк", 28),
            ("Honey", "თაფლი", "Мёд", 8),
            ("Ice Cream", "ნაყინი", "Мороженое", 16),
            ("Fruit Platter", "ხილის ასორტი", "Фруктовое ассорти", 39),
            ("Traditional Georgian Sweets Platter", "ქართული ტრადიციული ნუგბარი", "Ассорти традиционных грузинских сладостей", 45),
        ]),
        (("Snacks", "სნექები", "Снеки"), [
            ("Salted Nuts", "თხილი მარილიანი", "Солёные орехи", 12),
            ("Georgian Hazelnuts", "თხილი ქართული", "Грузинский фундук", 14),
            ("Cashews", "ქეშიუ", "Кешью", 18),
        ]),
    ]),
    (("Drinks", "სასმელები", "Напитки"), [
        (("Coffee", "ყავა", "Кофе"), [
            ("Espresso", "ესპრესო", "Эспрессо", 9),
            ("Americano", "ამერიკანო", "Американо", 10),
            ("Cappuccino", "კაპუჩინო", "Капучино", 13),
            ("Cappuccino with Almond Milk", "კაპუჩინო ნუშის რძით", "Капучино на миндальном молоке", 15),
            ("Latte", "ლატე", "Латте", 15),
            ("Macchiato", "მაკიატო", "Макиато", 15),
            ("Iced Coffee", "ცივი ყავა", "Холодный кофе", 18),
            ("Turkish Coffee", "თურქული ყავა", "Кофе по-турецки", 8),
            ("Hot Chocolate", "ცხელი შოკოლადი", "Горячий шоколад", 19),
            ("Milk", "რძე", "Молоко", 6),
        ]),
        (("Tea", "ჩაი", "Чай"), [
            ("Tea Bag", "ჩაი (პაკეტი)", "Чай в пакетике", 11, ("Black, green, wild berry", "შავი, მწვანე, ტყის კენკრა", "Чёрный, зелёный, лесные ягоды")),
            ("Loose Leaf Tea", "დასაყენებელი ჩაი", "Заварной чай", 15, ("Black, green, peach, mint", "შავი, მწვანე, ატამი, პიტნა", "Чёрный, зелёный, персик, мята")),
        ]),
        (("Soft Drinks", "გამაგრილებელი სასმელები", "Безалкогольные напитки"), [
            ("Still Water 0.5 L", "წყალი 0.5 ლ", "Вода без газа 0,5 л", 5),
            ("Sparkling Mineral Water 0.5 L", "მინერალური წყალი გაზიანი 0.5 ლ", "Минеральная вода с газом 0,5 л", 6),
            ("Soda 0.33 L", "გაზიანი სასმელი 0.33 ლ", "Газированный напиток 0,33 л", 7, ("Coca-Cola, Fanta, Sprite, Schweppes", "კოკა-კოლა, ფანტა, სპრაიტი, შვეპსი", "Кока-кола, Фанта, Спрайт, Швепс")),
            ("Lemonade 0.5 L", "ლიმონათი 0.5 ლ", "Лимонад 0,5 л", 8),
            ("Energy Drink", "ენერგეტიკული სასმელი", "Энергетический напиток", 13),
        ]),
        (("House-Made Lemonade", "სახლის ლიმონათი", "Домашний лимонад"), [
            ("House-Made Lemonade", "სახლის ლიმონათი", "Домашний лимонад", (15, 35)),
        ]),
        (("Wine", "ღვინო", "Вино"), [
            ("Mulled Wine", "გლინტვეინი", "Глинтвейн", (30, None)),
            ("House White Wine, Rkatsiteli", "სახლის თეთრი ღვინო, რქაწითელი", "Домашнее белое вино Ркацители", (15, 50)),
            ("House Red Wine, Saperavi", "სახლის წითელი ღვინო, საფერავი", "Домашнее красное вино Саперави", (17, 70)),
            ("Rtvelisi Ojaleshi Red, Semi-Sweet", "რთველისი ოჯალეში წითელი, ნახევრად ტკბილი", "Rtvelisi Оджалеши красное полусладкое", (None, 95)),
            ("Rtvelisi Ojaleshi Rosé", "რთველისი ოჯალეში როზე", "Rtvelisi Оджалеши розе", (None, 99)),
            ("Gonghadze Tvishi", "ღონღაძის ტვიში", "Гонгадзе Твиши", (None, 95)),
        ]),
        (("Mildiani Wines", "მილდიანის ღვინოები", "Вина Mildiani"), [
            ("Mildiani Rkatsiteli", "მილდიანის რქაწითელი", "Mildiani Ркацители", (20, 90)),
            ("Mildiani Rkatsiteli Qvevri Bouquet", "მილდიანი რქაწითელი ქვევრის ბუკეტი", "Mildiani Ркацители «Квеври букет»", (32, 140)),
            ("Mildiani Mtsvane", "მილდიანის მწვანე", "Mildiani Мцване", (20, 60)),
            ("Mildiani Kisi", "მილდიანი ქისი", "Mildiani Киси", (None, 90)),
            ("Mildiani Kisi Qvevri Bouquet", "მილდიანი ქისი ქვევრის ბუკეტი", "Mildiani Киси «Квеври букет»", (30, 150)),
            ("Mildiani Tvishi Semi-Sweet Premium", "მილდიანი ტვიში ნახევრად ტკბილი პრემიუმი", "Mildiani Твиши полусладкое Премиум", (27, 150)),
            ("Mildiani Rosé", "მილდიანი როზე", "Mildiani Розе", (20, 70)),
            ("Mildiani Alazani Valley", "მილდიანი ალაზნის ველი", "Mildiani Алазанская долина", (20, 90)),
            ("Mildiani Saperavi", "მილდიანი საფერავი", "Mildiani Саперави", (19, 70)),
            ("Mildiani Saperavi Qvevri Bouquet", "მილდიანი საფერავი ქვევრის ბუკეტი", "Mildiani Саперави «Квеври букет»", (32, 150)),
            ("Mildiani Kindzmarauli", "მილდიანი ქინძმარაული", "Mildiani Киндзмараули", (27, 95)),
            ("Mildiani Khvanchkara", "მილდიანის ხვანჭკარა", "Mildiani Хванчкара", (33, 150)),
            ("Mildiani Ojaleshi", "მილდიანის ოჯალეში", "Mildiani Оджалеши", (None, 180)),
            ("Mildiani Mukuzani Special Reserve", "მილდიანი მუკუზანი სპეციალური რეზერვი", "Mildiani Мукузани Special Reserve", (43, 200)),
            ("Mildiani Usakhelauri", "მილდიანი უსახელაური", "Mildiani Усахелаури", (None, 350)),
        ]),
        (("Sparkling Wine", "შუშხუნა ღვინო", "Игристое вино"), [
            ("Georgian Sparkling Wine", "ქართული შუშხუნა ღვინო", "Грузинское игристое вино", (None, 75)),
            ("Prosecco", "პროსეკო", "Просекко", (None, 100)),
        ]),
        (("Beer", "ლუდი", "Пиво"), [
            ("Natakhtari", "ნატახტარი", "Натахтари", 15),
            ("Heineken", "ჰაინეკენი", "Heineken", 15),
            ("Corona", "კორონა", "Corona", 18),
            ("Black Lion", "შავი ლომი", "Black Lion", 19),
        ]),
        (("Cocktails", "კოქტეილები", "Коктейли"), [
            ("Aperol Spritz", "აპეროლ შპრიცი", "Апероль Шприц", 35),
            ("Mojito", "მოხიტო", "Мохито", 30),
            ("Margarita", "მარგარიტა", "Маргарита", 30),
            ("Daiquiri", "დაიქირი", "Дайкири", 29),
            ("Cosmopolitan", "კოსმოპოლიტენი", "Космополитен", 30),
            ("Cuba Libre", "კუბა ლიბრე", "Куба Либре", 30),
            ("Gin & Tonic", "ჯინ-ტონიკი", "Джин-тоник", 30),
            ("Tequila Sunrise", "ტეკილა სანრაიზი", "Текила Санрайз", 27),
            ("Whiskey Sour", "ვისკი საუერი", "Виски Сауэр", 34),
            ("Amaretto Sour", "ამარეტო საუერი", "Амаретто Сауэр", 30),
            ("Mai Tai", "მაი თაი", "Май Тай", 35),
            ("Basil Smash", "ბეზილ სმეში", "Бэзил Смэш", 35),
            ("Missionary's Downfall", "მისიონერის დაცემა", "Падение миссионера", 35),
            ("Negroni", "ნეგრონი", "Негрони", 40),
            ("French 75", "ფრენჩ 75", "Френч 75", 40),
            ("Long Island Iced Tea", "ლონგ აილენდი", "Лонг-Айленд", 40),
            ("Long Island Energy", "ლონგ აილენდ ენერჯი", "Лонг-Айленд Энерджи", 47),
            ("Vodka Red Bull", "არაყი რედ ბულით", "Водка с Red Bull", 27),
        ]),
        (("Vodka & Chacha", "არაყი და ჭაჭა", "Водка и чача"), [
            ("Chacha", "ჭაჭა", "Чача", 11),
            ("Mildiani Chacha", "მილდიანის ჭაჭა", "Чача Mildiani", 15),
            ("Absolut Blue", "Absolut Blue", "Absolut Blue", 15),
            ("Koskenkorva", "Koskenkorva", "Koskenkorva", 16),
            ("Grey Goose", "Grey Goose", "Grey Goose", 23),
            ("Beluga", "Beluga", "Beluga", 35),
        ]),
        (("Whisky", "ვისკი", "Виски"), [
            ("Jim Beam", "Jim Beam", "Jim Beam", 20),
            ("Tullamore Dew", "Tullamore Dew", "Tullamore Dew", 20),
            ("Fireball", "Fireball", "Fireball", 20),
            ("Jameson", "Jameson", "Jameson", 25),
            ("Ballantine's", "Ballantine's", "Ballantine's", 26),
            ("Monkey Shoulder", "Monkey Shoulder", "Monkey Shoulder", 29),
            ("Jack Daniel's", "Jack Daniel's", "Jack Daniel's", 30),
            ("Johnnie Walker Red Label", "Johnnie Walker Red Label", "Johnnie Walker Red Label", 30),
            ("Chivas Regal 12 Year", "Chivas Regal 12 წლიანი", "Chivas Regal 12 лет", 30),
            ("Johnnie Walker Black Label", "Johnnie Walker Black Label", "Johnnie Walker Black Label", 35),
            ("Glenmorangie", "Glenmorangie", "Glenmorangie", 35),
            ("Chivas Regal 18 Year", "Chivas Regal 18 წლიანი", "Chivas Regal 18 лет", 65),
        ]),
        (("Cognac & Brandy", "კონიაკი", "Коньяк и бренди"), [
            ("Sarajishvili", "სარაჯიშვილი", "Сараджишвили", 20),
            ("Sarajishvili VSOP", "სარაჯიშვილი VSOP", "Сараджишвили VSOP", 30),
            ("Hennessy VS", "Hennessy VS", "Hennessy VS", 45),
            ("Rémy Martin VSOP", "Rémy Martin VSOP", "Rémy Martin VSOP", 49.60),
            ("Hennessy VSOP", "Hennessy VSOP", "Hennessy VSOP", 50),
        ]),
        (("Gin, Rum & Tequila", "ჯინი, რომი და ტეკილა", "Джин, ром и текила"), [
            ("Gordon's Gin", "ჯინი Gordon's", "Джин Gordon's", 11.80),
            ("Bombay Sapphire Gin", "ჯინი Bombay Sapphire", "Джин Bombay Sapphire", 18),
            ("Beefeater Gin", "ჯინი Beefeater", "Джин Beefeater", 25),
            ("Bacardi Carta Blanca", "Bacardi Carta Blanca", "Bacardi Carta Blanca", 17),
            ("Captain Morgan Dark", "Captain Morgan Dark", "Captain Morgan Dark", 17),
            ("Captain Morgan Spiced Gold", "Captain Morgan Spiced Gold", "Captain Morgan Spiced Gold", 17),
            ("Olmeca Blanco", "Olmeca Blanco", "Olmeca Blanco", 20),
            ("Olmeca Gold", "Olmeca Gold", "Olmeca Gold", 20),
            ("Jose Cuervo", "Jose Cuervo", "Jose Cuervo", 24),
        ]),
        (("Liqueurs & Aperitifs", "ლიქიორები და აპერიტივები", "Ликёры и аперитивы"), [
            ("Malibu", "Malibu", "Malibu", 17),
            ("Cointreau", "Cointreau", "Cointreau", 17),
            ("Kahlúa", "Kahlúa", "Kahlúa", 18),
            ("Disaronno", "Disaronno", "Disaronno", 18),
            ("Baileys", "Baileys", "Baileys", 18),
            ("Aperol", "Aperol", "Aperol", 18),
            ("Campari", "Campari", "Campari", 18),
            ("Martini Rosso", "მარტინი როსო", "Мартини Россо", 22),
            ("Martini Bianco", "მარტინი ბიანკო", "Мартини Бьянко", 22),
            ("Martini Extra Dry", "მარტინი ექსტრა დრაი", "Мартини Экстра Драй", 22),
            ("Jägermeister", "Jägermeister", "Jägermeister", 22),
        ]),
    ]),
]

TEXT = {
    "en": {
        "template": "restaurant.html",
        "out": "menu.html",
        "path": "/menu",
        "title": "Restaurant and Bar Menu | Hotel Monte Gudauri",
        "description": ("The restaurant and bar menu at Hotel Monte in Gudauri: Georgian and European dishes, "
                        "khachapuri, mtsvadi, wines, cocktails and spirits, with prices in GEL."),
        "h1": "Menu",
        "intro": "Georgian and European cooking from our restaurant, and drinks from the lounge bar.",
        "note": "All prices are in Georgian lari (₾) and include 18% VAT and service charge.",
        "nav_label": "Menu sections",
        "glass": "Glass",
        "bottle": "Bottle",
    },
    "ka": {
        "template": "ka/restaurant.html",
        "out": "ka/menu.html",
        "path": "/ka/menu",
        "title": "რესტორნისა და ბარის მენიუ | სასტუმრო მონტე გუდაური",
        "description": ("სასტუმრო მონტეს რესტორნისა და ბარის მენიუ გუდაურში: ქართული და ევროპული კერძები, "
                        "ხაჭაპური, მწვადი, ღვინო, კოქტეილები და სასმელები, ფასები ლარში."),
        "h1": "მენიუ",
        "intro": "ქართული და ევროპული კერძები ჩვენი რესტორნიდან და სასმელები ლაუნჯ-ბარიდან.",
        "note": "ყველა ფასი მითითებულია ლარში (₾) და მოიცავს 18% დღგ-ს და მომსახურების საფასურს.",
        "nav_label": "მენიუს განყოფილებები",
        "glass": "ჭიქა",
        "bottle": "ბოთლი",
    },
    "ru": {
        "template": "ru/restaurant.html",
        "out": "ru/menu.html",
        "path": "/ru/menu",
        "title": "Меню ресторана и бара | Отель Monte Гудаури",
        "description": ("Меню ресторана и бара отеля Monte в Гудаури: грузинская и европейская кухня, "
                        "хачапури, мцвади, вина, коктейли и крепкие напитки, цены в лари."),
        "h1": "Меню",
        "intro": "Грузинская и европейская кухня нашего ресторана и напитки лаунж-бара.",
        "note": "Все цены указаны в грузинских лари (₾) и включают НДС 18% и плату за обслуживание.",
        "nav_label": "Разделы меню",
        "glass": "Бокал",
        "bottle": "Бутылка",
    },
}

SITE = "https://montegudauri.com"

# Column headings for sections with two prices; other two-price sections use glass and bottle.
COLUMNS = {
    "House-Made Lemonade": (("Glass", "ჭიქა", "Бокал"), ("1 L", "1 ლ", "1 л")),
}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def price(value):
    return f"{value:.2f}" if value % 1 else f"{value:.0f}"


def esc(text):
    return html.escape(text, quote=True)


def restaurant_path(lang):
    return TEXT[lang]["path"].replace("/menu", "/restaurant")


def build_body(lang):
    i = LANGS.index(lang)
    out = [f'<nav class="menu_nav" aria-label="{esc(TEXT[lang]["nav_label"])}">']
    for group, _ in MENU:
        out.append(f'    <a href="#{slug(group[0])}">{esc(group[i])}</a>')
    out.append('</nav>')

    for group, sections in MENU:
        gid = slug(group[0])
        out.append(f'<section class="menu_group" id="{gid}" aria-labelledby="{gid}-title">')
        out.append(f'    <h2 class="menu_group_title" id="{gid}-title">{esc(group[i])}</h2>')
        out.append('    <div class="menu_sections">')
        for name, items in sections:
            out.append(f'    <section class="menu_section" id="{slug(name[0])}">')
            out.append(f'        <h3>{esc(name[i])}</h3>')
            two = all(isinstance(item[3], tuple) for item in items)
            out.append('        <ul class="menu_items">')
            if two:
                default = ((TEXT["en"]["glass"], TEXT["ka"]["glass"], TEXT["ru"]["glass"]),
                           (TEXT["en"]["bottle"], TEXT["ka"]["bottle"], TEXT["ru"]["bottle"]))
                col1, col2 = (c[i] for c in COLUMNS.get(name[0], default))
                out.append(
                    '            <li class="menu_item menu_item_head" aria-hidden="true"><span class="menu_item_name"></span>'
                    f'<span class="menu_item_prices"><span>{esc(col1)}</span>'
                    f'<span>{esc(col2)}</span></span></li>'
                )
            for item in items:
                if two:
                    cells = []
                    for value, label in zip(item[3], (col1, col2)):
                        if value is None:
                            cells.append('<span class="menu_price_none" aria-hidden="true">–</span>')
                        else:
                            cells.append(f'<span><span class="sr-only">{esc(label)}: </span>{price(value)} ₾</span>')
                    price_html = f'<span class="menu_item_prices">{"".join(cells)}</span>'
                else:
                    price_html = f'<span class="menu_item_price">{price(item[3])} ₾</span>'
                note_html = f'<span class="menu_item_note">{esc(item[4][i])}</span>' if len(item) > 4 else ''
                out.append(
                    '            <li class="menu_item">'
                    f'<span class="menu_item_name">{esc(item[i])}{note_html}</span>{price_html}</li>'
                )
            out.append('        </ul>')
            out.append('    </section>')
        out.append('    </div>')
        out.append('</section>')
    return "\n".join("            " + line for line in out)


def build_page(lang):
    t = TEXT[lang]
    url = SITE + t["path"]
    template = (ROOT / t["template"]).read_text(encoding="utf-8")
    head, rest = template.split("<main>", 1)
    _, footer = rest.split("</main>", 1)

    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["description"]}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{t["description"]}">', head)
    head = re.sub(r"<title>[^<]*</title>", f"<title>{t['title']}</title>", head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t["title"]}">', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', head)
    # Point the hreflang alternates and the language menu at the menu pages.
    for code in LANGS:
        head = head.replace(f'href="{SITE}{restaurant_path(code)}"', f'href="{SITE}{TEXT[code]["path"]}"')
        head = head.replace(f'<a href="{restaurant_path(code)}" class="language-option"',
                            f'<a href="{TEXT[code]["path"]}" class="language-option"')
    head = re.sub(r'\s*<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swiper[^"]*">', "", head)
    # The menu pages have no reservation button in the header.
    head = re.sub(r'\s*<a class="make_reservation" href="[^"]*">[^<]*</a>', "", head)

    footer = re.sub(r'\s*<script src="https://cdn.jsdelivr.net/npm/swiper.*?</script>\s*<script>.*?</script>', "", footer, flags=re.S)

    main_html = f"""<main>
        <article class="menu_page">
            <section class="initial_card menu_intro">
                <h1>{esc(t["h1"])}</h1>
                <p>{esc(t["intro"])}</p>
                <p class="menu_note">{esc(t["note"])}</p>
            </section>
{build_body(lang)}
        </article>
    </main>"""

    (ROOT / t["out"]).write_text(head + main_html + footer, encoding="utf-8")


def main():
    for lang in LANGS:
        build_page(lang)
    count = sum(len(items) for _, sections in MENU for _, items in sections)
    print(f"Wrote {', '.join(TEXT[l]['out'] for l in LANGS)} with {count} items each")


if __name__ == "__main__":
    main()
