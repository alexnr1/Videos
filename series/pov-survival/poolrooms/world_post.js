// ---------------------------------------------------------------- post: bloom + lens (chromatic aberration, vignette, grain, slight barrel)
const COMP = new ADD.EffectComposer(R); COMP.setPixelRatio(1); COMP.setSize(GLW, GLH);
COMP.addPass(new ADD.RenderPass(SC, CAM));
const BLOOM = new ADD.UnrealBloomPass(new THREE.Vector2(GLW / 2, GLH / 2), 0.55, 0.4, 0.9); COMP.addPass(BLOOM);
COMP.addPass(new ADD.OutputPass());
const LENS = new ADD.ShaderPass({ uniforms: { tDiffuse: { value: null }, time: { value: 0 }, ca: { value: 1.0 }, vig: { value: 0.75 }, grain: { value: 0.06 }, red: { value: 0 }, blk: { value: 0 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float time, ca, vig, grain, red, blk; varying vec2 vUv;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
    void main(){ vec2 c = vUv - 0.5; float r2 = dot(c,c); vec2 uv = 0.5 + c*(1.0 - 0.06*r2);
      vec2 off = c * 0.006 * ca;
      vec3 col = vec3(texture2D(tDiffuse, uv + off).r, texture2D(tDiffuse, uv).g, texture2D(tDiffuse, uv - off).b);
      col *= 1.0 - vig*smoothstep(0.18, 0.85, r2*1.7); col = mix(col, col*col*(3.0-2.0*col), 0.25); col *= vec3(0.96, 1.0, 1.04);
      float g = h(vUv*vec2(720.0,1280.0) + fract(time*7.13)*100.0) - 0.5; col += g*grain;
      col = mix(col, col*vec3(1.0,0.25,0.2) + vec3(0.25,0.0,0.0), red);
      col *= 1.0 - blk;
      gl_FragColor = vec4(col, 1.0); }` });
COMP.addPass(LENS);

