# Trigger tests: decision-maker-messages

## Should trigger

"The client asked yesterday if the export feature is ready. It passed review today but is not deployed. Write the reply."

Expected: the skill runs. It asks for or reads the client's exact message, writes only what is new (passed review, not deployed, what the client decides), avoids promising a date, and gives the full text.

## Should not trigger

"Write 'ok, thanks' to my teammate."

Expected: the skill does not run. A short confirmation is written by the sender.
