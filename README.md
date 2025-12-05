# Contacts

A flask webapplication for managing contacts

## Uages

```bash
git clone https://ithub.com:hvanderlaan/contacts.git
cd contacts
python3 -m venv .venv
source .venv/bin/activate
pip install requirements.txt
cp contacts/.env.example contacts/.env
vi contacts/.env # chamge secret
python3 server.py

# Or use docker compse
git clone https://ithub.com:hvanderlaan/contacts.git
cd contacts
cp contacts/.env.example contacts/.env
vi contacts/.env # chamge secret
docker compose up -d
```