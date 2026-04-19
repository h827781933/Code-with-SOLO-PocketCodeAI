# PyInstaller 配置文件

block_cipher = None

a = Analysis(['main.py'],
             pathex=['/workspace/PocketCodeAI'],
             binaries=[],
             datas=[
                 ('src/agents', 'src/agents'),
                 ('src/models', 'src/models'),
                 ('src/video', 'src/video'),
                 ('src/ui', 'src/ui'),
                 ('data', 'data'),
                 ('models', 'models')
             ],
             hiddenimports=[
                 'src.agents',
                 'src.models',
                 'src.video',
                 'src.ui'
             ],
             hookspath=[],
             runtime_hooks=[],
             excludes=[],
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher,
             noarchive=False)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

executable = EXE(pyz,
              a.scripts,
              a.binaries,
              a.zipfiles,
              a.datas,
              [],
              name='PocketCodeAI',
              debug=False,
              bootloader_ignore_signals=False,
              strip=False,
              upx=True,
              upx_exclude=[],
              runtime_tmpdir=None,
              console=True,
              disable_windowed_traceback=False,
              target_arch=None,
              codesign_identity=None,
              entitlements_file=None)
