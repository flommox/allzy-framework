# P09 synthetic fixtures

**Nicht-produktiv.** Alle Daten sind frei erfundene Testobjekte für Schema-, Hash- und Semantikregeln. Auch `P09_EXTERNAL_TEST_EVIDENCE` mit `result=PASS` oder `authenticity_status=VERIFIED_PRIMARY` ist **kein** wirklich ausgeführter Test. Die Textlogs sind ausdrücklich synthetisch. Der Validator darf diese Daten ausschließlich als Testfixtures benutzen, nie als produktives Gate-C-Evidence.

Die Invalidfälle tragen ein Feld `category=schema|semantic`, unabhängig vom Zielobjekt. Ein Fall gilt nur als bestanden, wenn das konkrete Schema oder die entsprechende semantische Invariante ihn zurückweist. Die Basisdatei je Typ ist das gleichnamige `valid_*.json`.
