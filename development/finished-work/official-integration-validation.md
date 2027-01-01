# Official integration validation plan

**Status:** Validation framework; no official PR submitted.
**Applies to:** Redesigned beta before reconstructing changes against official CE.

## 1. Content and architecture
- [ ] Every pillar has a clear purpose and canonical page ownership.
- [ ] No duplicated full explanations across pillars.
- [ ] Every beta page has a disposition and official mapping, or is explicitly beta-only.
- [ ] Scientific claims, mode semantics, assumptions and limitations checked against official CE and target release.
- [ ] Terminology consistent with official CE usage.

## 2. Sphinx and navigation
- [ ] Build with the repository's documented dependency set.
- [ ] Run strict build with warnings treated as errors where supported.
- [ ] Every intended page is included in a toctree or deliberately excluded.
- [ ] No orphaned pages unless intentional and documented.
- [ ] Internal doc references, labels, anchors and external links checked.
- [ ] Sidebar, homepage cards, breadcrumbs and search behave as intended.
- [ ] Redirects/legacy URL decisions recorded for retired pages.

## 3. Software and API accuracy
- [ ] API names, signatures, parameters and outputs match the selected CE release.
- [ ] Generated API pages remain generated from source, not manually duplicated.
- [ ] Configuration and plugin instructions verified against implementation.
- [ ] Version-sensitive statements explicitly identify their version.

## 4. Practical examples
- [ ] Installation instructions tested in a clean environment.
- [ ] Classification tutorials executed.
- [ ] Regression tutorials executed.
- [ ] Probabilistic regression semantics and examples verified.
- [ ] Optional capabilities tested or clearly labelled as untested.
- [ ] Notebook outputs and dependencies reviewed.
- [ ] Data provenance and licensing checked.

## 5. Figures and assets
- [ ] Figure terminology matches the surrounding text.
- [ ] Images are legible at rendered size and have useful alt text.
- [ ] Source assets and licences are recorded.
- [ ] No broken or stale image references.

## 6. Reviewer and migration traceability
- [ ] Every reviewer comment has a disposition.
- [ ] Merged/split/moved pages have source-to-destination records.
- [ ] Retired official pages have preservation and incoming-link evidence.
- [ ] No reviewer correction is claimed as complete without evidence.

## 7. Official integration gate
- [ ] Current official default-branch head rechecked.
- [ ] Crosswalk updated against that head.
- [ ] PRs divided into focused, reviewable scopes.
- [ ] Each PR has a purpose, change map, tests and reviewer traceability.
- [ ] Official maintainer approval and merge are tracked separately from beta completion.

# Validation evidence — `docs/approved-architecture-beta`, 1 January 2027

Environment: Linux, Python 3.13, CE 1.1.2 from this repository, `docs/requirements-doc.txt`.

## Completed

| Check | Result |
|---|---|
| Baseline build (`92c978fe`) | Succeeded, 1 warning: the crepes intersphinx inventory was unreachable from the build machine |
| Redesigned build | Succeeded, the same single warning. No toctree, reference or directive warnings. |
| Internal links and anchors | 189 pages, 0 broken, no baseline page lost (`check_internal_links.py`) |
| One sidebar parent per page | Passed |
| Approved labels and card counts | Passed (`test_approved_architecture_20270101.py`) |
| Stage and optional-capability cells | Executed; recorded outputs reproduced |
| Use-case scripts | All five ran; two content problems recorded in the migration log |
| Lifecycle explorer | All 8 mode and preparation combinations and all 27 components open the right panel; keyboard use works |
| No-JavaScript fallback | All 27 component entries present and expandable |
| Mobile layout (390 px) | No horizontal overflow on any page |
| Desktop, mobile, light and dark | Representative pages inspected |
| Mermaid diagrams | All seven on the architecture page parse and render with Mermaid CLI |

## Existing documentation tests

The suite had 56 failures on the baseline. It now has 104 in 499 tests: 55 of the baseline failures remain and 49 are new. The new failures were reviewed. One is an **official** test (PR-CONF-02). The others are beta tests that require the previous labels, page parents or homepage text, which the approved architecture replaces. They were left unchanged for review.

<details><summary>New failures</summary>

- `get_started/test_quickstart_continuity.py::test_next_steps_reach_methods_and_software_integration`
- `get_started/test_quickstart_hub.py::test_executable_pages_keep_their_url_and_move_to_python_tutorials[quickstart_guarded]`
- `glossary/test_glossary.py::test_homepage_links_to_glossary_in_sidebar_and_footer`
- `glossary/test_glossary.py::test_landing_pages_link_to_the_glossary_once[sections/understand-ce.md]`
- `index/test_homepage.py::test_audience_and_reference_sidebar_routes_are_preserved`
- `index/test_homepage.py::test_definition_is_followed_directly_by_one_quick_start_action`
- `index/test_homepage.py::test_footer_metadata_keeps_beta_marker_and_required_tier`
- `index/test_homepage.py::test_four_documentation_cards_each_answer_their_own_question`
- `index/test_homepage.py::test_homepage_has_three_parts_and_commercial_services_comes_last`
- `index/test_homepage.py::test_project_and_resources_links_project_contribute_glossary_and_github`
- `index/test_homepage.py::test_semantics_pointer_sits_below_the_cards`
- `test_accessibility_20261119.py::test_sidebar_tree_is_a_named_navigation_landmark`
- `test_devex_20261118.py::test_api_reference_starts_from_the_wrapper_and_lists_exceptions`
- `test_devex_20261118.py::test_homepage_routes_readers_without_code_or_figures`
- `test_navigation.py::test_top_level_toctree_targets_exist`
- `test_overnight_refinement_20261118.py::test_tutorial_hub_gives_a_reading_order`
- `test_pillar_navigation.py::test_pillars_and_audience_routes_are_independent`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[appendices/changelog_links-sections/project-evolution]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[contributor/plugin-contract-software/index]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[foundations/concepts/calibration_methods-sections/how-ce-works]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[foundations/concepts/explanation_structures-software/index]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[foundations/concepts/index-sections/how-ce-works]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[foundations/governance/index-sections/project-evolution]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[foundations/how-to/configure_runtime-software/index]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[foundations/how-to/index-sections/in-practice]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[foundations/how-to/integrate_with_pipelines-software/index]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[foundations/how-to/interpret_explanations-sections/in-practice]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[get-started/apply-to-your-data-sections/in-practice]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[get-started/first-explanation-python-get-started/installation]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[get-started/installation-get-started/index]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[get-started/ml-foundations-sections/how-ce-works]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[get-started/quickstart_guarded-tutorials/index]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[get-started/try-in-browser-get-started/index]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[practitioner/evaluate_ce-sections/in-practice]`
- `test_pillar_navigation.py::test_topic_has_one_sidebar_parent[tutorials/index-sections/in-practice]`
- `test_reader_journeys.py::test_each_step_links_to_the_next[beginner]`
- `test_reader_journeys.py::test_each_step_links_to_the_next[developer]`
- `test_reader_journeys.py::test_each_step_links_to_the_next[practitioner]`
- `test_section_landing_pages.py::test_compare_page_has_one_descriptive_label`
- `test_section_landing_pages.py::test_in_practice_routes_point_to_existing_destinations`
- `test_section_landing_pages.py::test_landing_pages_are_sidebar_overviews_not_orphans[sections/how-ce-works]`
- `test_section_landing_pages.py::test_landing_pages_are_sidebar_overviews_not_orphans[sections/in-practice]`
- `test_section_landing_pages.py::test_landing_pages_are_sidebar_overviews_not_orphans[sections/project-evolution]`
- `test_section_landing_pages.py::test_landing_pages_are_sidebar_overviews_not_orphans[sections/understand-ce]`
- `test_section_landing_pages.py::test_prediction_contract_has_one_canonical_reference`
- `test_section_landing_pages.py::test_project_landing_routes_to_readme_and_feedback`
- `test_software_migration.py::test_legacy_software_pages_forward_to_canonical_content[foundations/concepts/architecture-software/architecture/index]`
- `test_software_migration.py::test_legacy_software_pages_forward_to_canonical_content[sections/software-integration-software/index]`
- `test_what_and_why_progression.py::test_regulation_entry_is_relabelled_and_not_a_compliance_claim`

</details>

## Public preview

Published on 1 January 2027 in the existing Read the Docs project `ce-redesigned-beta`, as the separate version `docs-approved-architecture-beta`. The `latest` version still builds from `docs/redesigned-beta`.

- URL: <https://ce-redesigned-beta.readthedocs.io/en/docs-approved-architecture-beta/>
- First build: #37129846, succeeded in 1 min 29 s from commit `459e817f`.
- Checked live: homepage, *How CE Works* including formulas, the lifecycle explorer page, and the architecture page with its diagrams.

## Not done

- A strict `-W` build with network access to the crepes inventory.
- External link check. The build machine could not reach most sites.
- Execution of the older tutorials, notebooks and browser labs (PR-REC-03).
- Testing with assistive technology or with real users.
- Scientific confirmation by the CE authors.

## Reader journeys (each step confirmed as a link in the built page; no user testing)

| Reader | Route |
|---|---|
| Newcomer | Home → Get started → Try CE without installation → CE by Example → Interpret results |
| Researcher | Home → Understanding CE → How CE Works → Calibrated interval semantics; Home → Project & Contribute → Theory & Literature → Replication Workflow |
| Practitioner | Home → CE in Practice → Tutorials → Integrate CE → Evaluate CE → Operate and Maintain CE |
| Engineer | Home → CE Library Lifecycle → explorer → Functional Implementation → API Reference |
| Contributor | Home → Project & Contribute → Contributing Guidelines → Extending CE → plugin contract |
