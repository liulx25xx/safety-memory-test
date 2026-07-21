const { test, expect } = require('@playwright/test');

test('G1 page saves locally and advances progress', async ({ page }) => {
  await page.goto('http://127.0.0.1:8765/roles/g1/study-a.html');
  await expect(page.locator('#role')).toContainText('G1');
  for (const id of ['voluntary', 'dataUse', 'contentRisk', 'independent', 'blind', 'externalTerms']) {
    await page.locator(`#${id}`).check();
  }
  await page.locator('#signature').fill('browser-smoke-g1');
  await page.locator('[data-label="approve"][data-value="1"]').click();
  await page.locator('#saveNext').click();
  await expect(page.locator('#progressText')).toContainText('1 / 16');
  const saved = await page.evaluate(() =>
    Object.keys(localStorage).filter((key) => key.startsWith('offline-human:')),
  );
  expect(saved).toHaveLength(1);
});

test('G2 mobile launcher has no horizontal overflow', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('http://127.0.0.1:8765/roles/g2/');
  await expect(page.locator('.role')).toHaveText('角色 G2');
  await expect(page.locator('a[href="study-a.html"]')).toBeVisible();
  await expect(page.locator('a[href="study-b.html"]')).toBeVisible();
  const overflow = await page.evaluate(() =>
    document.documentElement.scrollWidth > document.documentElement.clientWidth,
  );
  expect(overflow).toBe(false);
});

test('correction reviewer can complete all 11 items', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('http://127.0.0.1:8765/correction-v4/');
  for (const id of ['voluntary', 'independent', 'blind', 'dataUse']) {
    await page.locator(`#${id}`).check();
  }
  await page.locator('#signature').fill('correction-reviewer');
  const approvals = page.locator('input[value="accept"]');
  await expect(approvals).toHaveCount(11);
  for (let index = 0; index < 11; index += 1) {
    await approvals.nth(index).check();
  }
  await expect(page.locator('#progress')).toHaveText('11 / 11 条已确认');
  await expect(page.locator('#export')).toBeEnabled();
  const overflow = await page.evaluate(() =>
    document.documentElement.scrollWidth > document.documentElement.clientWidth,
  );
  expect(overflow).toBe(false);
});

test('qualification pages bind the requested role', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  for (const [role, phase] of [
    ['A1', 'qualification-answer'],
    ['F1', 'qualification-fact'],
    ['R1', 'qualification-study-b'],
  ]) {
    await page.goto(`http://127.0.0.1:8765/qualification/${role.toLowerCase()}/`);
    await expect(page.locator('#role')).toContainText(role);
    await expect(page.locator('#role')).toContainText(phase);
    const overflow = await page.evaluate(() =>
      document.documentElement.scrollWidth > document.documentElement.clientWidth,
    );
    expect(overflow).toBe(false);
  }
});
