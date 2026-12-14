# Illustrative compact contract — local title normalization

Synthetic example only. Owner: example.owner. Scope: example.local.utility.
Intent `example.intent.title`: user receives a title with surrounding whitespace removed.
Yang `example.yang.title`: accept an input string; trim leading/trailing whitespace. If the trimmed string is empty return an explicit invalid-title result without effects. Otherwise return the trimmed string. No persistence or external effects. Do not change other formatting.
Verification `example.verify.title`: observe positive input `  hello  ` -> `hello`; whitespace-only input -> invalid-title; no external effects. Test oracle specified; no software test executed.
