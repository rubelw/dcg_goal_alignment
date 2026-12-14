# Accessibility

Aim for WCAG 2.1 Level AA on the playbook's public pages and documents. This independent project helps districts practice accessible publishing. The checks below cover the fictional Board portal reader page. Other pages, forms, maps, media, and source attachments still need review.

## Publish a record people can use

- Put the decision, evidence, and next report in plain HTML. Give each page a title, a main heading, and descriptive links. Keep the official source available. When readers need a PDF, check its tags and reading order and provide equivalent accessible content as needed.
- Give charts and maps a text path with the same figures, relationships, and source links. Provide captions for applicable recordings and labels for form fields.
- Run the automated check on pull requests and before a Pages deployment. Check the keyboard route, focus visibility, contrast, and narrow layouts. Review reading order with a screen reader and test links and attachments on a phone. Record the scope, result, and open gaps.
- Use the [Department of Justice Title II web guidance](https://www.ada.gov/resources/web-rule-first-steps/) when adapting the playbook for a public district. Check the rules that apply to the district and the record type.

## What we checked

The fictional reader page is in [the Pages source](docs/board-portal/fictional-practice.html). The accessibility test uses axe and a keyboard-only route to the decision, evidence, and next report. See the [pilot notes](analysis/guides/public-board-portal-pilot.md) for the manual review and limits. An automated pass covers the rules the test can check.

To check the reader page locally, run these commands from the repository root:

```sh
npm ci --prefix tests/accessibility
npm --prefix tests/accessibility exec -- playwright install chromium
npm --prefix tests/accessibility test
```

## Report a barrier

[Open an accessibility issue](https://github.com/rubelw/dcg_goal_alignment/issues/new) with the page, what you tried, and what got in the way. Include your browser or assistive technology if useful. Share only information suitable for a public issue.

## Actual DCG case-summary regression check

The rendered-site Playwright suite now also scans the actual DCG case summary at 1280px and 390px, checks for horizontal overflow, reaches the full audit link by keyboard, and verifies the evidence and implementation destinations. It runs in the existing Pages CI build. This check covers the summary and its link destinations, not the accessibility of external GitHub pages or source PDFs. Manual screen-reader review and the complete source-to-follow-up route remain open.
