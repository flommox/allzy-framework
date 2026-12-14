# P12 – 48 Positiv-/Negativ-Akzeptanzszenarien

Der Testplan ist Architekturdefinition; die 5.089 maschinellen Quellprüfungen sind getrennt tatsächlich ausgeführt, aber **keine** der 48 Produktakzeptanzszenarien wird als an einer späteren Checker-Runtime ausgeführt behauptet.

| Test | Requirement | Klasse | Setup | Erwartung |
| --- | --- | --- | --- | --- |
| P12-T-001-P01 | YYSCC-FIN-001 | POSITIVE | unique_122_ids | all 122 IDs unique |
| P12-T-001-P02 | YYSCC-FIN-001 | POSITIVE | single_owner_per_id | exactly one owner |
| P12-T-001-P03 | YYSCC-FIN-001 | POSITIVE | all_12_owners_present | P01-P12 owner partition |
| P12-T-001-P04 | YYSCC-FIN-001 | POSITIVE | all_required_acceptance_anchors | each MUST has acceptance and negative |
| P12-T-001-N01 | YYSCC-FIN-001 | NEGATIVE | duplicate_id | reject duplicated MUST ID |
| P12-T-001-N02 | YYSCC-FIN-001 | NEGATIVE | no_owner | reject orphan requirement |
| P12-T-001-N03 | YYSCC-FIN-001 | NEGATIVE | second_owner | reject two owners |
| P12-T-001-N04 | YYSCC-FIN-001 | NEGATIVE | test_without_owner | reject test reference outside owner |
| P12-T-002-P01 | YYSCC-FIN-002 | POSITIVE | twelve_zip_sources | all P00-P11 present |
| P12-T-002-P02 | YYSCC-FIN-002 | POSITIVE | original_hash_matches | all frozen digests match |
| P12-T-002-P03 | YYSCC-FIN-002 | POSITIVE | topological_dependencies | dependency DAG closed |
| P12-T-002-P04 | YYSCC-FIN-002 | POSITIVE | p11_has_all_nested | P11 contains all P00-P10 originals |
| P12-T-002-N01 | YYSCC-FIN-002 | NEGATIVE | missing_p07 | reject missing P07 |
| P12-T-002-N02 | YYSCC-FIN-002 | NEGATIVE | tampered_p11 | reject changed P11 bytes |
| P12-T-002-N03 | YYSCC-FIN-002 | NEGATIVE | dependency_cycle | reject phase cycle |
| P12-T-002-N04 | YYSCC-FIN-002 | NEGATIVE | false_embedded_hash | reject non-identical nested source |
| P12-T-003-P01 | YYSCC-FIN-003 | POSITIVE | all_schemas_meta_valid | schema metas match 2020-12 |
| P12-T-003-P02 | YYSCC-FIN-003 | POSITIVE | positive_fixtures_validate | examples pass declared schemas |
| P12-T-003-P03 | YYSCC-FIN-003 | POSITIVE | refs_resolve | referenced URNs known |
| P12-T-003-P04 | YYSCC-FIN-003 | POSITIVE | cross_owner_invariants_documented | 24 invariants and one resolution |
| P12-T-003-N01 | YYSCC-FIN-003 | NEGATIVE | unresolved_ref | reject unknown URN |
| P12-T-003-N02 | YYSCC-FIN-003 | NEGATIVE | utility_zero_release | block utility exit0 gate |
| P12-T-003-N03 | YYSCC-FIN-003 | NEGATIVE | schema_invalid_positive | reject invalid positive example |
| P12-T-003-N04 | YYSCC-FIN-003 | NEGATIVE | ai_conflict_as_pass | block AI semantically overriding formal failure |
| P12-T-004-P01 | YYSCC-FIN-004 | POSITIVE | second_pass_independent | second pass does not import previous validators |
| P12-T-004-P02 | YYSCC-FIN-004 | POSITIVE | review_all_owner_docs | review owner contracts directly |
| P12-T-004-P03 | YYSCC-FIN-004 | POSITIVE | replay_archives | fresh extracted archive tests |
| P12-T-004-P04 | YYSCC-FIN-004 | POSITIVE | independence_limit_disclosed | third party not falsely claimed |
| P12-T-004-N01 | YYSCC-FIN-004 | NEGATIVE | author_report_only | do not call phase selfreport independent |
| P12-T-004-N02 | YYSCC-FIN-004 | NEGATIVE | fake_external_audit | reject claim of external assessor |
| P12-T-004-N03 | YYSCC-FIN-004 | NEGATIVE | uncounted_source | do not hide manifest exceptions |
| P12-T-004-N04 | YYSCC-FIN-004 | NEGATIVE | unreplayed_sample | reject claiming runtime without execution |
| P12-T-005-P01 | YYSCC-FIN-005 | POSITIVE | scoped_freeze | documentation only |
| P12-T-005-P02 | YYSCC-FIN-005 | POSITIVE | all_hashes_included | freeze bound to archives |
| P12-T-005-P03 | YYSCC-FIN-005 | POSITIVE | p12_decision_logged | CLI interpretation versioned |
| P12-T-005-P04 | YYSCC-FIN-005 | POSITIVE | future_reopen_defined | changes invalidate freeze |
| P12-T-005-N01 | YYSCC-FIN-005 | NEGATIVE | no_manifest | block freeze missing manifest |
| P12-T-005-N02 | YYSCC-FIN-005 | NEGATIVE | utility_zero_as_gate | block utility exit0 |
| P12-T-005-N03 | YYSCC-FIN-005 | NEGATIVE | frozen_with_p1 | block unresolved P1 |
| P12-T-005-N04 | YYSCC-FIN-005 | NEGATIVE | absolute_bugfree | reject all-bugs-proof claim |
| P12-T-006-P01 | YYSCC-FIN-006 | POSITIVE | no_required_vendors | core independent |
| P12-T-006-P02 | YYSCC-FIN-006 | POSITIVE | offline_contract_available | local JSON/CLI spec |
| P12-T-006-P03 | YYSCC-FIN-006 | POSITIVE | optional_provider_adapter | adapters optional |
| P12-T-006-P04 | YYSCC-FIN-006 | POSITIVE | no_product_specific_taxonomy | consumer boundary preserved |
| P12-T-006-N01 | YYSCC-FIN-006 | NEGATIVE | require_allzy_sdk | reject mandatory vendor SDK |
| P12-T-006-N02 | YYSCC-FIN-006 | NEGATIVE | cloud_only | reject server required |
| P12-T-006-N03 | YYSCC-FIN-006 | NEGATIVE | vendor_only_ci | reject CI monopoly |
| P12-T-006-N04 | YYSCC-FIN-006 | NEGATIVE | unsupported_as_pass | reject unsupported capability returning PASS |

### Replay-Prüfungen tatsächlich ausgeführt
1. Baseline SHA-256 und Zip CRC. 2. File-Manifest und Member-Closure. 3. Requirement IDs und Test-Anker. 4. JSON Schema Meta / referential URNs. 5. Positive sinthetische Beispiele. 6. Original-Quellen-SHA. 7. Separate phaseneigene Validator-Replays als unterstützende Gegenprüfung. Keine dieser Prüfungen beweist eine implementierte Softwarefunktion.
