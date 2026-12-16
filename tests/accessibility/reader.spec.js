const { expect, test } = require('@playwright/test');
const { AxeBuilder } = require('@axe-core/playwright');
const { roles: workloadRoles } = require('../../docs/_data/dcg_policy_impacts.json');

test('the fictional Board portal passes the automated WCAG scan at desktop and phone widths', async ({ page }) => {
  for (const width of [1280, 390]) {
    await page.setViewportSize({ width, height: 844 });
    await page.goto('/board-portal/fictional-practice.html');
    const { violations } = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
      .analyze();
    expect(violations, `axe violations at ${width}px`).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
  }
});

async function openSectionByKeyboard(page, tabs, label, heading) {
  await page.goto('/board-portal/fictional-practice.html');
  await page.keyboard.press('Tab');
  await expect(page.getByRole('link', { name: 'Skip to main content' })).toBeFocused();
  await page.keyboard.press('Enter');
  await expect(page.getByRole('main')).toBeFocused();

  for (let tab = 0; tab < tabs; tab++) await page.keyboard.press('Tab');
  const link = page.getByRole('link', { name: label, exact: true });
  await expect(link).toBeFocused();
  await expect(link).toHaveCSS('outline-style', 'solid');
  await page.keyboard.press('Enter');
  await expect(page.getByRole('heading', { name: heading, exact: true })).toBeFocused();
}

test('the keyboard route reaches each record heading and source', async ({ page }) => {
  const routes = [
    ['See the proposal and decision', 'Proposal and decision', 'Read the fictional April 26 decision record', 'april-decision', '7–0'],
    ['Read the winter evidence', 'Winter evidence', 'Read the fictional winter evidence record', 'winter-evidence', '64 of 100'],
    ['Find the next report', 'Next report', 'Read the fictional follow-up record', 'follow-up', 'March 29, 2027'],
  ];
  for (const [index, [label, heading, source, record, evidence]] of routes.entries()) {
    await openSectionByKeyboard(page, index + 1, label, heading);
    await page.keyboard.press('Tab');
    await expect(page.getByRole('link', { name: source, exact: true })).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(new RegExp('/board-portal/records[.]html#' + record + '$'));
    await expect(page.locator('section[aria-labelledby="' + record + '"]')).toContainText(evidence);
  }
});

test('a signed-out reader can request the tagged PDF by keyboard', async ({ page }) => {
  await openSectionByKeyboard(page, 2, 'Read the winter evidence', 'Winter evidence');
  await page.keyboard.press('Tab');
  await page.keyboard.press('Tab');
  const pdf = page.getByRole('link', { name: 'Open the tagged winter evidence (PDF)', exact: true });
  await expect(pdf).toBeFocused();
  await expect(pdf).toHaveCSS('outline-style', 'solid');
  const [response] = await Promise.all([
    page.waitForResponse(response => new URL(response.url()).pathname === '/board-portal/fictional-winter-reading.pdf'),
    page.keyboard.press('Enter'),
  ]);
  expect(response.status()).toBe(200);
  expect(response.headers()['content-type']).toMatch(/^application\/pdf\b/);
});

test('Board portal home opens the DCG meeting list and links to practice separately', async ({ page }) => {
  await page.goto('/board-portal/');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Dallas Center–Grimes Board portal');
  await page.getByRole('link', { name: 'May 18, 2026 · Regular meeting' }).click();
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('May 18, 2026 DCG Board meeting');
  await page.getByRole('link', { name: 'Board portal home' }).click();
  await page.getByRole('link', { name: 'Open the fictional Board decision practice' }).click();
  await expect(page).toHaveURL(/fictional-practice[.]html$/);
  await expect(page.getByText('Independent fictional practice')).toBeVisible();
});

test('weekly planning examples stay opt-in for every role', async ({ page }) => {
  test.setTimeout(60_000);
  test.skip(!process.env.PLAYBOOK_SITE_DIR, 'Requires a rendered Pages build');
  await page.route('/dcg_goal_alignment/**', route => {
    const url = new URL(route.request().url());
    url.pathname = url.pathname.replace(/^\/dcg_goal_alignment/, '');
    return route.continue({ url: url.href });
  });
  await page.goto('/dcg-case-study/workflows/workload-map/#recurring-workload');
  const panel = page.locator('#recurring-workload');
  await panel.getByRole('link', { name: 'Role details' }).click();
  await expect(page).toHaveURL(/#recurring-role-heading$/);
  await panel.locator('#recurring-chart-section > summary').click();
  const role = panel.getByLabel('Role', { exact: true });
  const available = panel.getByLabel('Available hours this week');
  const scheduled = panel.getByLabel('Work already in the schedule, in hours');
  const load = panel.getByRole('button', { name: /Load .*planning example/ });
  const confirmAvailable = panel.getByRole('button', { name: 'Confirm available hours for this week' });
  const confirmScheduled = panel.getByRole('button', { name: 'Confirm scheduled work hours for this week' });
  const options = role.locator('option');
  await expect(options).toHaveText(workloadRoles);
  for (const name of await options.allTextContents()) {
    await role.selectOption(name);
    await expect(available).toHaveValue('');
    await expect(scheduled).toHaveValue('');
    await expect(load).toBeVisible();
    await expect(confirmAvailable).toBeHidden();
    await expect(confirmScheduled).toBeHidden();
  }

  await role.selectOption('Student or family');
  const row = panel.getByRole('list', { name: 'Selected-week hours by role' })
    .getByRole('listitem')
    .filter({ has: page.getByRole('button', { name: 'Student or family', exact: true }) });
  await load.press('Enter');
  await expect(available).toBeFocused();
  await expect(available).toHaveValue('0.25');
  await expect(scheduled).toHaveValue('0.25');
  await expect(row).toContainText('Work hours unverified · available time unverified');
  await confirmScheduled.click();
  await expect(row).toContainText('0.25 known hours · available time unverified');
  await confirmAvailable.click();
  await expect(row).toContainText('0.25 known hours · 0.25 available hours');

  const week = panel.getByLabel('Week starting');
  const originalWeek = await week.inputValue();
  await week.fill(originalWeek === '2026-12-07' ? '2026-12-14' : '2026-12-07');
  await expect(available).toHaveValue('');
  await expect(scheduled).toHaveValue('');
  await expect(load).toBeVisible();
  await week.fill(originalWeek);
  await expect(available).toHaveValue('0.25');
  await expect(scheduled).toHaveValue('0.25');
});

for (const width of [320, 390]) {
  test(`phone layouts fit at ${width} px`, async ({ page }) => {
    test.skip(!process.env.PLAYBOOK_SITE_DIR, 'Requires a rendered Pages build');
    await page.setViewportSize({ width, height: 844 });
    await page.route('/dcg_goal_alignment/**', route => {
      const url = new URL(route.request().url());
      url.pathname = url.pathname.replace(/^\/dcg_goal_alignment/, '');
      return route.continue({ url: url.href });
    });

    for (const path of ['/dcg-case-study/workflows/workload-map/', '/forms/', '/codex-goal-helper/']) {
      await test.step(path, async () => {
        const response = await page.goto(path);
        expect(response?.ok()).toBe(true);
        if (path.includes('workload-map')) {
          for (const section of ['#annual-hours-by-role', '#recurring-workload', '#recurring-chart-section', '#weekly-workload', '#weekly-workload-samples']) {
            await page.locator(`${section} > summary`).click();
          }
          for (const chart of ['#map-roles', '#weekly-sample-roles', '#recurring-chart']) {
            const rows = page.locator(`${chart} > li`);
            await expect(rows).toHaveCount(workloadRoles.length);
            await expect(rows.first()).toBeVisible();
          }
        } else {
          await expect(page.locator('main pre').first()).toBeVisible();
        }

        const layout = await page.evaluate(async () => {
          await document.fonts.ready;
          return {
            width: window.innerWidth,
            pageOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
            overflowingExamples: [...document.querySelectorAll('main pre')]
              .filter(example => example.scrollWidth > example.clientWidth + 1)
              .map(example => example.textContent.trim().split('\n')[0]),
          };
        });
        expect(layout.width).toBe(width);
        expect(layout.pageOverflow, 'Page must fit the viewport').toBeLessThanOrEqual(1);
        expect(layout.overflowingExamples, 'Examples must fit without sideways scrolling').toEqual([]);
      });
    }
  });
}

test('the DCG case summary exposes audit evidence by keyboard at desktop and phone widths', async ({ page }) => {
  test.skip(!process.env.PLAYBOOK_SITE_DIR, 'Requires a rendered Pages build');
  await page.route('/dcg_goal_alignment/**', route => {
    const url = new URL(route.request().url());
    url.pathname = url.pathname.replace(/^\/dcg_goal_alignment/, '');
    return route.continue({ url: url.href });
  });
  for (const width of [1280, 390]) {
    await page.setViewportSize({ width, height: 844 });
    await page.goto('/dcg-case-study/');
    await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
    const { violations } = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
      .analyze();
    expect(violations, `DCG case summary axe violations at ${width}px`).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
    const audit = page.getByRole('link', { name: 'Full audit and prioritized recommendations · December 14', exact: true });
    let reached = false;
    for (let count = 0; count < 150; count++) {
      await page.keyboard.press('Tab');
      if (await audit.evaluate(element => element === document.activeElement)) {
        reached = true;
        break;
      }
    }
    expect(reached, 'Audit must be reachable without a pointer').toBe(true);
    await expect(audit).toHaveAttribute('href', /2026-12-14-dcg-full-audit[.]md$/);
    await expect(page.getByRole('link', { name: 'Use the audit implementation and evidence return packet', exact: true }))
      .toHaveAttribute('href', /dcg-current\/audit-implementation[.]md$/);
    await expect(page.getByRole('link', { name: 'Dated evidence check', exact: true }))
      .toHaveAttribute('href', /2026-12-14-record-check[.]md#december-14-audit-update/);
  }
});
