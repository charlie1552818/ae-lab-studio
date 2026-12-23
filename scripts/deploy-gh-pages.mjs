import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const rootDir = process.cwd();
const distDir = path.join(rootDir, 'dist');

if (!fs.existsSync(distDir)) {
  console.error('dist/ not found. Run `npm run build` first.');
  process.exit(1);
}

const runRoot = (args) => execFileSync('git', args, { cwd: rootDir, stdio: 'inherit' });
const worktreeDir = path.join(os.tmpdir(), `ae-lab-ghpages-${Date.now()}`);

function syncDirSelective(srcD, dstD) {
  fs.mkdirSync(dstD, { recursive: true });
  for (const e of fs.readdirSync(srcD, { withFileTypes: true })) {
    const sp = path.join(srcD, e.name);
    const dp = path.join(dstD, e.name);
    if (e.isDirectory()) {
      syncDirSelective(sp, dp);
    } else if (!fs.existsSync(dp) || fs.statSync(dp).size !== fs.statSync(sp).size) {
      fs.copyFileSync(sp, dp);
    }
  }
}

try {
  let hasRemoteGhPages = false;
  try {
    execFileSync('git', ['fetch', 'origin', 'gh-pages:refs/remotes/origin/gh-pages'], {
      cwd: rootDir,
      stdio: 'pipe',
    });
    hasRemoteGhPages = true;
  } catch {
    hasRemoteGhPages = false;
  }

  try {
    execFileSync('git', ['branch', '-D', 'gh-pages'], { cwd: rootDir, stdio: 'ignore' });
  } catch {
    // ignore
  }

  if (hasRemoteGhPages) {
    runRoot(['worktree', 'add', '-b', 'gh-pages', worktreeDir, 'origin/gh-pages']);
  } else {
    runRoot(['worktree', 'add', '--orphan', '-b', 'gh-pages', worktreeDir]);
  }

  const KEEP_HEAVY = new Set(['.git', 'materials', 'pdfjs-cmaps', 'pdfjs-standard-fonts']);
  for (const entry of fs.readdirSync(worktreeDir)) {
    if (KEEP_HEAVY.has(entry)) continue;
    fs.rmSync(path.join(worktreeDir, entry), { recursive: true, force: true });
  }

  for (const entry of fs.readdirSync(distDir)) {
    if (KEEP_HEAVY.has(entry)) {
      syncDirSelective(path.join(distDir, entry), path.join(worktreeDir, entry));
    } else {
      fs.cpSync(path.join(distDir, entry), path.join(worktreeDir, entry), { recursive: true });
    }
  }

  // Ensure .nojekyll exists at site root
  fs.writeFileSync(path.join(worktreeDir, '.nojekyll'), '');

  const runWt = (args) => execFileSync('git', args, { cwd: worktreeDir, stdio: 'inherit' });
  runWt(['add', '-A']);
  const status = execFileSync('git', ['status', '--porcelain'], {
    cwd: worktreeDir,
    encoding: 'utf8',
  }).trim();
  if (!status) {
    console.log('No changes to deploy to gh-pages.');
  } else {
    runWt(['commit', '-m', `Deploy ae-lab-studio (${new Date().toISOString().slice(0, 10)})`]);
    runWt(['push', '--progress', 'origin', 'gh-pages']);
    console.log('Successfully deployed ae-lab-studio to gh-pages.');
  }
} finally {
  try {
    execFileSync('git', ['worktree', 'remove', '--force', worktreeDir], {
      cwd: rootDir,
      stdio: 'ignore',
    });
  } catch {
    // ignore
  }
  fs.rmSync(worktreeDir, { recursive: true, force: true });
}
