const { expect, test } = require('@playwright/test');
const { AxeBuilder } = require('@axe-core/playwright');

test('the fictional Board portal passes the automated WCAG scan at desktop and phone widths', async ({ page }) => {
  for (const width of [1280, 390]) {
    await page.setViewportSize({ width, height: 844 });
    await page.goto('/board-portal/');
    const { violations } = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
      .analyze();
    expect(violations, `axe violations at ${width}px`).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
  }
});

test('the keyboard route reaches each record heading and source', async ({ page }) => {
  const routes = [
    ['See the proposal and decision', 'Proposal and decision', 'Read the fictional April 26 decision record'],
    ['Read the winter evidence', 'Winter evidence', 'Read the fictional winter evidence record'],
    ['Find the next report', 'Next report', 'Read the fictional follow-up record'],
  ];
  for (const [index, [label, heading, source]] of routes.entries()) {
    await page.goto('/board-portal/');
    await page.keyboard.press('Tab');
    await expect(page.getByRole('link', { name: 'Skip to main content' })).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page.getByRole('main')).toBeFocused();

    for (let tab = 0; tab <= index; tab++) await page.keyboard.press('Tab');
    const link = page.getByRole('link', { name: label, exact: true });
    await expect(link).toBeFocused();
    await expect(link).toHaveCSS('outline-style', 'solid');
    await page.keyboard.press('Enter');
    await expect(page.getByRole('heading', { name: heading, exact: true })).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(page.getByRole('link', { name: source, exact: true })).toBeFocused();
  }
});
