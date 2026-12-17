# LAB-01 – UPL Mining Data Platform : Infrastructure Setup

## Prérequis
- Ubuntu Server 24.04 (VM), Python 3.11, Docker + Docker Compose
- SQL Server (Windows) avec TCP/IP activé sur le port 1433
- Pilote Microsoft ODBC Driver 18

## Installation
1. `python3.11 -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. Copier `.env.example` en `.env` et renseigner les valeurs (ne jamais publier `.env`).

## MinIO
- `docker compose up -d`
- Créer les buckets `upl-bronze`, `upl-silver`, `upl-gold`
- Test : `python Scripts/test_minio.py`

## SQL Server
- Exécuter `Scripts/create_upl_dwh.sql` dans SSMS (après avoir défini le mot de passe)
- Test : `python Scripts/test_sqlserver.py`
