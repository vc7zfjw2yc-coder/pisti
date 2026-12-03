const { app, BrowserWindow, Menu } = require('electron');
const path = require('path');

function create() {
  const w = new BrowserWindow({
    width: 1280, height: 760, minWidth: 800, minHeight: 480,
    backgroundColor: '#0b3a24', title: 'Pişti',
    icon: path.join(__dirname, process.env.PISTI_PAGE ? 'oyuncu/icon-512.png' : 'icon-512.png'),
    autoHideMenuBar: true,
    webPreferences: { contextIsolation: true }
  });
  Menu.setApplicationMenu(null);
  // F11: tam ekran aç/kapat
  w.webContents.on('before-input-event', (e, input) => {
    if (input.type === 'keyDown' && input.key === 'F11') { w.setFullScreen(!w.isFullScreen()); e.preventDefault(); }
  });
  w.loadFile(path.join(__dirname, process.env.PISTI_PAGE || 'index.html'));
}
app.whenReady().then(create);
app.on('window-all-closed', () => app.quit());
