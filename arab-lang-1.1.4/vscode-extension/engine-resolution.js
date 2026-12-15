'use strict';
const fs = require('fs');
const path = require('path');
const { execFile } = require('child_process');
const PROBE = 'import json,sys,importlib.util; print(json.dumps({"executable":sys.executable,"version":list(sys.version_info[:3]),"venv":sys.prefix!=sys.base_prefix,"pip":importlib.util.find_spec("pip") is not None}))';
function probe(executable, prefix = []) {
    return new Promise(resolve => {
        execFile(executable, [...prefix, '-I', '-c', PROBE], { timeout: 7000, windowsHide: true, encoding: 'utf8', maxBuffer: 65536 }, (error, stdout) => {
            if (error) return resolve(null);
            try {
                const info = JSON.parse(stdout.trim());
                if (!Array.isArray(info.version) || info.version[0] !== 3 || info.version[1] < 10) return resolve(null);
                resolve({ executable: info.executable, prefix: [], info });
            } catch { resolve(null); }
        });
    });
}
function fromDirectory(candidate, platform = process.platform) {
    if (candidate && fs.existsSync(candidate) && fs.statSync(candidate).isDirectory()) {
        return path.join(candidate, platform === 'win32' ? 'Scripts/python.exe' : 'bin/python');
    }
    return candidate;
}
async function resolvePython(options = {}) {
    const candidates = [];
    if (options.configured) candidates.push([fromDirectory(options.configured), []]);
    if (options.selected) candidates.push([fromDirectory(options.selected), []]);
    if (options.workspace) {
        for (const folder of ['.arab-venv', '.venv', 'venv']) candidates.push([fromDirectory(path.join(options.workspace, folder)), []]);
    }
    if (options.configured && options.strictConfigured !== false) return probe(candidates[0][0], []);
    if ((options.platform || process.platform) === 'win32') candidates.push(['py', ['-3']], ['python', []], ['python3', []]);
    else candidates.push(['python3', []], ['python', []]);
    const visited = new Set();
    for (const [exe, args] of candidates) {
        if (!exe || visited.has(exe)) continue;
        visited.add(exe);
        const result = await probe(exe, args);
        if (result) return result;
    }
    return null;
}
module.exports = { probe, resolvePython, fromDirectory };
