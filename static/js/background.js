/* 3D "system network" background — nodes + connecting edges drifting in
   space, gently reacting to the cursor. Built with three.js (r128). */

(function () {
  if (typeof THREE === "undefined") return;

  const canvas = document.getElementById("bg-canvas");
  const scene = new THREE.Scene();

  const camera = new THREE.PerspectiveCamera(
    60,
    window.innerWidth / window.innerHeight,
    0.1,
    1000
  );
  camera.position.z = 60;

  const renderer = new THREE.WebGLRenderer({
    canvas,
    antialias: true,
    alpha: true,
  });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.setSize(window.innerWidth, window.innerHeight);

  // ---- Node field ----------------------------------------------------
  const NODE_COUNT = window.innerWidth < 760 ? 55 : 110;
  const SPREAD = 90;
  const nodes = [];

  const nodeGeo = new THREE.SphereGeometry(0.45, 8, 8);
  const nodeMatA = new THREE.MeshBasicMaterial({ color: 0x8b7cff });
  const nodeMatB = new THREE.MeshBasicMaterial({ color: 0x34d9a6 });

  const group = new THREE.Group();
  scene.add(group);

  for (let i = 0; i < NODE_COUNT; i++) {
    const mesh = new THREE.Mesh(nodeGeo, i % 5 === 0 ? nodeMatB : nodeMatA);
    mesh.position.set(
      (Math.random() - 0.5) * SPREAD * 2,
      (Math.random() - 0.5) * SPREAD * 1.2,
      (Math.random() - 0.5) * SPREAD
    );
    mesh.userData.velocity = new THREE.Vector3(
      (Math.random() - 0.5) * 0.03,
      (Math.random() - 0.5) * 0.03,
      (Math.random() - 0.5) * 0.03
    );
    group.add(mesh);
    nodes.push(mesh);
  }

  // ---- Connecting edges (redrawn each frame based on proximity) -----
  const lineMat = new THREE.LineBasicMaterial({
    color: 0x8b7cff,
    transparent: true,
    opacity: 0.18,
  });
  let lineSegments = new THREE.LineSegments(new THREE.BufferGeometry(), lineMat);
  scene.add(lineSegments);

  const MAX_DIST = 18;

  function rebuildEdges() {
    const positions = [];
    for (let i = 0; i < nodes.length; i++) {
      for (let j = i + 1; j < nodes.length; j++) {
        const d = nodes[i].position.distanceTo(nodes[j].position);
        if (d < MAX_DIST) {
          positions.push(
            nodes[i].position.x, nodes[i].position.y, nodes[i].position.z,
            nodes[j].position.x, nodes[j].position.y, nodes[j].position.z
          );
        }
      }
    }
    lineSegments.geometry.dispose();
    lineSegments.geometry = new THREE.BufferGeometry();
    lineSegments.geometry.setAttribute(
      "position",
      new THREE.Float32BufferAttribute(positions, 3)
    );
  }

  // ---- Mouse parallax --------------------------------------------------
  let mouseX = 0, mouseY = 0;
  window.addEventListener("mousemove", (e) => {
    mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
    mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
  });

  window.addEventListener("resize", () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
  });

  let frame = 0;
  function animate() {
    requestAnimationFrame(animate);
    frame++;

    nodes.forEach((n) => {
      n.position.add(n.userData.velocity);
      ["x", "y", "z"].forEach((axis) => {
        const bound = axis === "z" ? SPREAD / 2 : SPREAD;
        if (Math.abs(n.position[axis]) > bound) {
          n.userData.velocity[axis] *= -1;
        }
      });
    });

    // Recompute edges every few frames (perf)
    if (frame % 3 === 0) rebuildEdges();

    group.rotation.y += 0.0006;
    group.rotation.x += 0.0002;

    camera.position.x += (mouseX * 6 - camera.position.x) * 0.02;
    camera.position.y += (-mouseY * 4 - camera.position.y) * 0.02;
    camera.lookAt(scene.position);

    renderer.render(scene, camera);
  }
  animate();
})();
