### Page Object Model (POM) — wyjaśnienie ogólne

Page Object Model to wzorzec projektowy w automatyzacji testów UI, który oddziela logikę interakcji ze stroną (Page Objects) od logiki testowej (asercje i scenariusze w testach). Każda strona (lub spójny komponent strony) jest reprezentowana przez klasę z:
- lokatorami elementów,
- metodami operującymi na tych elementach (akcje i odczyty),
- opcjonalnie metodami weryfikującymi stan strony.

#### Dlaczego POM?
- Czytelność: testy stają się zwięzłe i opisowe (orchestrują gotowe czynności zamiast „klikać” niskopoziomowo).
- Reużywalność: logika UI jest w jednym miejscu — proste współdzielenie między testami.
- Odporność na zmiany: zmiana selektora/układu w UI wymaga poprawek tylko w jednym obiekcie strony.
- Utrzymanie: mniejsza duplikacja, wyraźny podział odpowiedzialności (SRP).

#### Zasady projektowe
- Jeden obiekt strony na jedną znaczącą stronę widoczną w aplikacji; powtarzalne elementy wydziel jako komponenty.
- Testy „chude”: testy układają kroki i sprawdzają asercje; detale interakcji i czekania — w Page Objects.
- Jawne czekania: używaj explicit waits wewnątrz metod stron, nie w testach.
- Stabilne lokatory: preferuj ID/aria-data-test; CSS > XPath (jeśli możliwe).
- Hermetyzacja: nie ujawniaj Selenium API w testach (np. `find_element`), zamiast tego oferuj metody domenowe (np. `add_to_cart_by_name`).

---

### POM w tym projekcie (Selenium + pytest, Sauce Demo)
Repo używa publicznego demo: https://www.saucedemo.com/ i Selenium 4 z Selenium Manager (bez `webdriver-manager`).

#### Kluczowe elementy
- `pages/base_page.py` — baza wspólna z eksplicit waits i helperami:
  - `open(url)`, `wait_visible(locator)`, `click(locator)`, `type(locator, text)`, `find`, `find_all`, `get_text`.
  - Dzięki temu poszczególne strony nie powielają logiki czekania i interakcji.
- Strony:
  - `pages/login_page.py` (`LoginPage`) — logowanie: `open_login(base_url)`, `login(user, pass)`, `get_error()`.
  - `pages/inventory_page.py` (`InventoryPage`) — lista produktów: `is_loaded()`, `products()`, `add_to_cart_by_name(name)`, `set_sort(value)`.
  - `pages/cart_page.py` (`CartPage`) — koszyk: `is_loaded()`, `items()`, `remove_by_name(name)`, `continue_shopping()`.
- Komponent:
  - `pages/components/header.py` (`Header`) — wspólny nagłówek z menu i koszykiem: `logout()`, `cart_count()`, `go_to_cart()`.
- Infrastruktura testów:
  - `tests/conftest.py` — fixture `driver` i `base_url`, opcje `--browser`, `--headless`. Selenium Manager automatycznie rozwiązuje sterowniki w `webdriver.Chrome(options=...)` / `webdriver.Edge(options=...)`.

#### Podział odpowiedzialności
- Page Objects: selektory i czynności użytkownika + czekania (np. `wait_clickable`).
- Testy: kroki scenariusza i asercje domenowe (np. „po dodaniu 2 produktów badge = 2”, „po logout wraca do login”).

---

### Jak czytać i rozszerzać obiekty stron w tym repo

#### Wspólny fundament: `BasePage`
Przykładowe użycie helperów wewnątrz strony:
```python
# w klasie strony
self.type(self.USERNAME, username)
self.type(self.PASSWORD, password)
self.click(self.LOGIN_BTN)
```
Dzięki temu testy nie zawierają wywołań `find_element`/`WebDriverWait` — robi to klasa strony.

#### Komponenty wielokrotnego użytku
`Header` to niezależny komponent używany przez `InventoryPage` i `CartPage`:
```python
# w InventoryPage
def header(self):
    return Header(self.driver)

# w teście
assert inventory.header().cart_count() == 2
```
Wydzielanie komponentów zmniejsza duplikację (np. nawigacja do koszyka, wylogowanie).

#### Stabilne lokatory i czytelne API
Zamiast odsłaniać selektory w testach, udostępniamy metody domenowe, np. `add_to_cart_by_name("Sauce Labs Backpack")` czy `set_sort("hilo")`. Testy stają się krótsze i bardziej opisowe.

---

### Przepływ przykładowych testów (z repo)
- Logowanie i weryfikacja przejścia do listy:
```python
login = LoginPage(driver)
login.open_login(base_url)
login.login("standard_user", "secret_sauce")
assert InventoryPage(driver).is_loaded()
```
- Dodanie do koszyka i sprawdzenie badge:
```python
inventory = InventoryPage(driver)
for name in ["Sauce Labs Backpack", "Sauce Labs Bike Light"]:
    inventory.add_to_cart_by_name(name)
assert inventory.header().cart_count() == 2
```
- Sortowanie produktów po cenie malejąco:
```python
inventory.set_sort("hilo")  # wartości: az, za, lohi, hilo
prices = [price for _, price in inventory.products()]
assert prices == sorted(prices, reverse=True)
```
- Wylogowanie z menu nagłówka:
```python
inventory.header().logout()
assert driver.current_url.startswith(base_url + "/")
```

---

### Najlepsze praktyki i anty‑wzorce

#### Dobre wzorce
- „Cienkie testy, grube strony”: test = scenariusz + asercja; detale UI w Page Objects.
- Jedno źródło prawdy dla lokatorów (klasa strony/komponentu), bez duplikacji w testach.
- Eksplicit waits w metodach stron, nie w testach.
- Nazwy metod odzwierciedlają zamiar użytkownika: `login`, `products`, `go_to_cart`, `remove_by_name`.
- Małe, spójne klasy; wydzielaj komponenty powtarzalne (header, sidebar, modal, tabela).

#### Anty‑wzorce 
- Bezpośrednie `driver.find_element(...)` w testach.
- Asercje zależne od niestabilnych selektorów (np. złożone XPath bez potrzeby).
- Mieszanie czekania (`sleep`) z explicit waits — preferuj jednolite podejście (tu: `WebDriverWait`).
- Przecieki Selenium API do testów (np. zwracanie „surowych” `WebElement` zamiast wartości domenowych, jeśli nie jest to potrzebne).

---

### Rozszerzanie projektu — wskazówki
- Nowa strona: dodaj plik w `pages/`, klasę dziedziczącą po `BasePage`, lokatory i metody domenowe; jeśli posiada wspólny nagłówek/stopkę, użyj istniejących komponentów.
- Nowy komponent: `pages/components/`, klasa z własnymi lokatorami i metodami; wstrzykuj `driver` tak jak w `Header`.
- Nowe testy: trzymaj się stylu — test operuje przez strony i wykonuje asercje, nie „klika” bezpośrednio.
- Konfiguracja przeglądarki: użyj `--browser` (`chrome`/`edge`) i `--headless`; Selenium Manager zadba o sterowniki.

---

### Zalety i koszty POM w pigułce
- Zalety: modularność, łatwiejsze utrzymanie, mniejsza kruchość, lepsza czytelność.
- Koszty: początkowy nakład na zaprojektowanie struktur, konieczność dyscypliny (utrzymywanie granicy test ↔ strona).



=================


### Co oznaczają markery `smoke` i `regression` w tym projekcie

W `pytest.ini` zdefiniowaliśmy dwa markery:
```ini
[pytest]
markers =
    smoke: quick smoke tests
    regression: full regression tests
```
Służą do kategoryzacji testów i wygodnego wybierania podzbiorów suite’u podczas uruchamiania.

#### `smoke`
- Cel: szybki „sanity check” krytycznych ścieżek (czy aplikacja wstaje i podstawowe funkcje działają).
- W tym repo: obejmuje najszybsze, kluczowe scenariusze, np. poprawne logowanie i dodanie produktów do koszyka.
- Przykłady:
  - `tests/test_login.py::test_login_success` ma `@pytest.mark.smoke`.
  - `tests/test_add_to_cart.py::test_add_items_and_verify_cart` ma zarówno `@pytest.mark.smoke`, jak i `@pytest.mark.regression` (bo jest ważny i jednocześnie częścią pełnej regresji).
- Jak uruchomić tylko smoke:
  ```bash
  pytest -m smoke --browser=chrome --headless
  ```

#### `regression`
- Cel: pełniejsza weryfikacja funkcjonalna — szersze pokrycie, więcej asercji/scenariuszy.
- W tym repo: zawiera wszystkie testy regresyjne (część z nich może też być `smoke`).
- Przykłady:
  - `tests/test_login.py::test_login_invalid_credentials_shows_error` — `@pytest.mark.regression`
  - `tests/test_sorting.py::test_sorting_changes_product_order` — `@pytest.mark.regression`
  - `tests/test_logout.py::test_logout_returns_to_login` — `@pytest.mark.regression`
  - `tests/test_add_to_cart.py::test_add_items_and_verify_cart` — `@pytest.mark.smoke` i `@pytest.mark.regression`
- Jak uruchomić regresję:
  ```bash
  pytest -m regression --browser=chrome -ra
  ```

### Częste użycia markerów
- Uruchom oba zbiory (smoke OR regression):
  ```bash
  pytest -m "smoke or regression"
  ```
- Wyklucz smoke (np. tylko regresja nie‑smoke):
  ```bash
  pytest -m "regression and not smoke"
  ```
- Połącz z filtrem nazw testów (np. tylko testy koszyka w smoke):
  ```bash
  pytest -m smoke -k cart
  ```

### Dodatkowe informacje
- Markery mogą się nakładać (tak jak w `test_add_to_cart.py`) — to normalne i wygodne.
- W CI często uruchamia się `smoke` na każdym commitcie/PR dla szybkiego feedbacku, a `regression` np. nocą lub przed releasem.
- Listę dostępnych markerów możesz zobaczyć komendą:
  ```bash
  pytest --markers
  ```
- Aby dodać marker do nowego testu, dopisz dekorator nad funkcją testową, np.:
  ```python
  @pytest.mark.smoke
  def test_new_critical_flow(...):
      ...
  ```
