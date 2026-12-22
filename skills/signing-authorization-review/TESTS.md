# Trigger tests: signing-authorization-review

## Should trigger

"Our bot gets an OAuth token from the user and then asks a signing service to sign trades. Check if the design holds when the user revokes access."

Expected: the skill runs. It lists what the token and the signatures bind, builds the check-point table, writes what revocation stops at each point, and checks that retries and status reads re-check the grant.

## Should not trigger

"Add a 'remember me' checkbox to the login page."

Expected: the skill does not run. A session preference with no authority over value is ordinary login work.
