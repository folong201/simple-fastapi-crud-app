
## Instructions d'exécution

1. Créez un environnement virtuel et activez-le :

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate     # Windows
```

2. Installez les dépendances :

```bash
pip install -r requirements.txt
```

3. Créez un fichier `.env` (ou exportez `MONGO_URI`) en vous basant sur `.env.example`.

4. Lancez l'application :

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

5. L'API sera disponible sur `http://localhost:8000` et la doc interactive sur `http://localhost:8000/docs`.

---

## Endpoints (résumé)

- `POST /products` — créer un produit (body: `ProductIn`)
- `GET /products` — lister tous les produits
- `GET /products/{product_id}` — récupérer un produit
- `PUT /products/{product_id}` — mettre à jour (body: `ProductUpdate`)
- `DELETE /products/{product_id}` — supprimer

---