const { chromium } = require('playwright');
const [, , file, out, cx, cy, cz, tx, ty, tz, fov, dt] = process.argv;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 540 } });
  await pg.goto('file://' + file + '?t=0');
  await pg.evaluate(a => { cv.width = 1920; cv.height = 1080; SC = 2; const t = T_.CHOMP + a[7];
    R3.setSize(1920, 1080, false); applyPose(red, redPose(t)); camAt(t); setWorld(t);
    cam.position.set(a[0], a[1], a[2]); cam.fov = a[6]; cam.updateProjectionMatrix(); cam.lookAt(a[3], a[4], a[5]);
    ANG.light.intensity = 260; prey.visible = false; ANG.jaw.rotation.x = 0.6; R3.render(scene, cam); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(glc, 0, 0, 1920, 1080); }, [cx, cy, cz, tx, ty, tz, fov, dt].map(Number));
  const url = await pg.evaluate(() => cv.toDataURL('image/png')); require('fs').writeFileSync(out, Buffer.from(url.split(',')[1], 'base64')); await b.close(); })();
