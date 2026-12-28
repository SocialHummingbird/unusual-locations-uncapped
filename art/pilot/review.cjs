// Render the two review sheets locally. The game references stay outside the source tree.
const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const { existsSync } = require('node:fs')
const { resolve, join } = require('node:path')
const { pathToFileURL, fileURLToPath } = require('node:url')

const folder = resolve(__dirname, '../../dist-preview/vanilla-pilot')

async function inspect(page) {
    const errors = []
    page.on('pageerror', error => errors.push(error.message))
    page.on('requestfailed', request => errors.push(request.url()))
    await page.goto(pathToFileURL(join(folder, 'review.html')).href)
    const ready = () => page.evaluate(async () => {
        await document.fonts.ready
        await Promise.all([...document.images].map(image => image.decode()))
    })
    await ready()
    for (const url of await page.locator('a').evaluateAll(links => links.map(link => link.href))) {
        assert(url.startsWith('file:///') && existsSync(fileURLToPath(url)), url)
    }
    assert.equal(await page.locator('a.new img').count(), 14)
    assert.equal(await page.locator('a.source img').count(), 28)
    const scaled = await page.locator('a.sample img').evaluateAll(images =>
        images.filter(i => i.width !== i.naturalWidth || i.height !== i.naturalHeight).map(i => i.src))
    assert.deepEqual(scaled, [])
    for (const name of ['locations', 'units']) {
        await page.locator('#' + name).screenshot({
            path: join(folder, name + '.png'),
            style: 'nav{visibility:hidden !important}'
        })
    }
    for (const version of ['r27/', 'build/']) {
        await page.locator('#old').click()
        await ready()
        assert.equal(await page.locator('.sample.new img[src^="' + version + '"]').count(), 14)
    }
    for (const width of [1360, 990, 720, 390, 350]) {
        await page.setViewportSize({ width, height: 820 })
        for (const size of [120, 60]) {
            await page.locator('#magnify').click()
            if (width >= 720)
                assert.equal(await page.locator('.card img').first().evaluate(i => i.width), size)
            assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), width)
        }
    }
    assert.deepEqual(errors, [])
    console.log('14 centre panels and 28 reference images at native size.')
    console.log('Verified local links, both switches, image decoding and layout at five widths.')
}

async function main() {
    const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined })
    try {
        await inspect(await browser.newPage({ viewport: { width: 1360, height: 950 }, deviceScaleFactor: 1 }))
    } finally {
        await browser.close()
    }
}

main().catch(error => {
    console.error(error)
    process.exitCode = 1
})
