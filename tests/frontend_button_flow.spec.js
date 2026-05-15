const { test, expect } = require('@playwright/test');

test('workspace shortcut buttons activate their target panels without blank screen', async ({ page }) => {
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  page.on('console', msg => {
    if (msg.type() === 'error') errors.push(msg.text());
  });

  await page.goto('http://127.0.0.1:8080/', { waitUntil: 'networkidle' });

  await page.click('.nav-item[data-view="generate"]');
  await page.getByRole('button', { name: '原始日志' }).click();
  await expect(page.locator('#sendtest.tab-content.active')).toBeVisible();
  await expect(page.locator('#sendtest .panel-title')).toContainText('原始日志发送');

  await page.click('.nav-item[data-view="generate"]');
  await page.getByRole('button', { name: '性能测试' }).first().click();
  await expect(page.locator('#test.tab-content.active')).toBeVisible();
  await expect(page.locator('#test .panel-title').first()).toContainText('性能测试');

  await page.click('.nav-item[data-view="scheduler"]');
  await page.getByRole('button', { name: '原始发送' }).click();
  await expect(page.locator('#sendtest.tab-content.active')).toBeVisible();

  await page.click('.nav-item[data-view="scheduler"]');
  await page.getByRole('button', { name: '性能测试' }).first().click();
  await expect(page.locator('#test.tab-content.active')).toBeVisible();

  await page.click('.nav-item[data-view="history"]');
  await page.getByRole('button', { name: '性能结果' }).click();
  await expect(page.locator('#test.tab-content.active')).toBeVisible();

  expect(errors).toEqual([]);
});
