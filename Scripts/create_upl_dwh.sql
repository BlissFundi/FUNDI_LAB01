-- Création de la base et du login ETL
CREATE DATABASE UPL_DWH;
GO
CREATE LOGIN upl_etl WITH PASSWORD = '<MOT_DE_PASSE_A_DEFINIR>', CHECK_POLICY = OFF;
GO
USE UPL_DWH;
GO
CREATE USER upl_etl FOR LOGIN upl_etl;
ALTER ROLE db_datareader ADD MEMBER upl_etl;
-- Permissions d'écriture prévues pour le futur ETL (à activer plus tard)
-- ALTER ROLE db_datawriter ADD MEMBER upl_etl;
GO
