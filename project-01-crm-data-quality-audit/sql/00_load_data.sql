-- 00_load_data.sql
-- Load the synthetic CSVs into SQLite.
-- Run from the project root:  sqlite3 crm.db < sql/00_load_data.sql
-- (The .mode/.import lines are sqlite3 CLI commands, not standard SQL.)

.mode csv
.import data/accounts.csv accounts
.import data/contacts.csv contacts
.import data/opportunities.csv opportunities

-- Sanity check: row counts should match the README data table.
SELECT 'accounts' AS table_name, COUNT(*) AS rows_loaded FROM accounts
UNION ALL
SELECT 'contacts', COUNT(*) FROM contacts
UNION ALL
SELECT 'opportunities', COUNT(*) FROM opportunities;
