-- 01_duplicate_accounts.sql
-- Question:   Are there duplicate accounts sharing the same domain?
-- Why it matters: duplicates split pipeline and activity history across
--                 records, so account-level reporting understates reality.
-- Result:     TODO - run it, paste the headline number here and in the report.

SELECT
    domain,
    COUNT(*) AS account_records,
    GROUP_CONCAT(account_id, ', ') AS account_ids,
    GROUP_CONCAT(account_name, ' | ') AS name_variants
FROM accounts
WHERE domain IS NOT NULL AND TRIM(domain) <> ''
GROUP BY domain
HAVING COUNT(*) > 1
ORDER BY account_records DESC, domain;

-- TODO (your next queries, one file each):
-- 02_contacts_missing_or_invalid_email.sql
-- 03_orphan_contacts.sql
-- 04_open_opportunities_without_owner.sql
-- 05_overdue_open_opportunities.sql
-- 06_open_opportunities_bad_amount.sql
-- 07_stage_probability_mismatch.sql
-- 08_accounts_missing_industry_or_country.sql
-- 09_stale_opportunities.sql
-- 10_inconsistent_country_values.sql
