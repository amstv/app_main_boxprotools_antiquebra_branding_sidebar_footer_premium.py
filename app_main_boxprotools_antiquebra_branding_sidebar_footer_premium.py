import tkinter as tk
from tkinter import ttk
from pathlib import Path

from modules import masterizacao, video, audio, imagem, meta, documentos, editor, meta

TITLE = 'BoxPróTools'
BASE_DIR = Path(__file__).resolve().parent


class BoxProToolsApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.master_view = None
        self.root.title(TITLE)
        self.root.geometry('1400x900')
        self.root.minsize(1200, 800)
        self._configure_basic_styles()
        self._build_ui()
        self.root.protocol('WM_DELETE_WINDOW', self._on_close)

    def _configure_basic_styles(self):
        style = ttk.Style()
        try:
            style.theme_use('clam')
        except Exception:
            pass
        bg = '#222225'
        panel = '#2b2b30'
        text = '#f2f2f2'
        muted = '#b0b0b5'
        selected = '#383840'
        self.root.configure(bg=bg)
        style.configure('TNotebook', background=bg, borderwidth=0)
        style.configure('TNotebook.Tab', background=panel, foreground=text, padding=(10, 6))
        style.map('TNotebook.Tab', background=[('selected', selected)], foreground=[('selected', text)])
        style.configure('TFrame', background=bg)
        style.configure('Section.TFrame', background=panel)
        style.configure('Title.TLabel', background=bg, foreground=text, font=('Segoe UI Semibold', 14))
        style.configure('Subtitle.TLabel', background=bg, foreground=muted, font=('Segoe UI', 10))
        style.configure('Header.TLabel', background=panel, foreground=text, font=('Segoe UI Semibold', 11))
        style.configure('Soft.TLabelframe', background=panel, foreground=text)
        style.configure('Soft.TLabelframe.Label', background=panel, foreground=text)
        style.configure('Primary.TButton', background=panel, foreground=text, padding=(10, 5))
        style.map('Primary.TButton', background=[('active', '#3a3a42')], foreground=[('disabled', muted)])

    def _build_ui(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        self.tab_master = ttk.Frame(self.notebook)
        self.tab_meta = ttk.Frame(self.notebook)
        self.tab_imagem = ttk.Frame(self.notebook)
        self.tab_audio = ttk.Frame(self.notebook)
        self.tab_video = ttk.Frame(self.notebook)
        self.tab_editor = ttk.Frame(self.notebook)
        self.tab_documentos = ttk.Frame(self.notebook)
        self.tab_painel = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_master, text='Masterização')
        self.notebook.add(self.tab_meta, text='Meta')
        self.notebook.add(self.tab_imagem, text='Imagem')
        self.notebook.add(self.tab_audio, text='Áudio')
        self.notebook.add(self.tab_video, text='Vídeo')
        self.notebook.add(self.tab_editor, text='Editor')
        self.notebook.add(self.tab_documentos, text='Documentos')
        self.notebook.add(self.tab_painel, text='Painel')

        self._build_master_tab()
        self._build_meta_tab()
        self._build_imagem_tab()
        self._build_audio_tab()
        self._build_video_tab()
        self._build_editor_tab()
        self._build_documentos_tab()
        self._build_painel_tab()

    def _build_header(self, parent, titulo: str, subtitulo: str):
        container = ttk.Frame(parent)
        container.pack(fill='x', padx=16, pady=(14, 10))
        ttk.Label(container, text=titulo, style='Title.TLabel').pack(anchor='w')
        ttk.Label(container, text=subtitulo, style='Subtitle.TLabel').pack(anchor='w', pady=(2, 0))

    def _build_placeholder_body(self, parent, texto: str):
        frame = ttk.LabelFrame(parent, text='Em construção', style='Soft.TLabelframe')
        frame.pack(fill='both', expand=True, padx=16, pady=(0, 16))
        ttk.Label(frame, text=texto, style='Subtitle.TLabel').pack(anchor='w', padx=10, pady=10)

    def _build_master_tab(self):
        self.master_view = masterizacao.attach(self.tab_master)

    def _build_meta_tab(self):
        self._build_header(self.tab_meta, 'Meta', 'Tratamento de Meta Dados de Mídias.')
        self._build_placeholder_body(self.tab_meta, 'Área para leitura, edição e limpeza de metadados de arquivos de áudio, imagem e vídeo.')

    def _build_imagem_tab(self):
        try:
            imagem.attach(self.tab_imagem)
        except Exception:
            self._build_header(self.tab_imagem, 'Imagem', 'Conversão, Redimensionamento e Ícones.')
            self._build_placeholder_body(self.tab_imagem, 'Módulo para converter formatos de imagem, redimensionar e gerar ícones .ico com presets.')

    def _build_audio_tab(self):
        try:
            audio.attach(self.tab_audio)
        except Exception:
            self._build_header(self.tab_audio, 'Áudio', 'Conversor de Áudio MP3 WAV WAVE OGG.')
            self._build_placeholder_body(self.tab_audio, 'Conversor de arquivos de áudio entre formatos com presets de qualidade.')

    def _build_video_tab(self):
        try:
            video.attach(self.tab_video)
        except Exception:
            self._build_header(self.tab_video, 'Vídeo', 'Download de Vídeo por Link para MP4/MP3/WAV.')
            self._build_placeholder_body(self.tab_video, 'Ferramentas para baixar vídeos por link e extrair áudio.')

    def _build_editor_tab(self):
        try:
            editor.attach(self.tab_editor)
        except Exception:
            self._build_header(self.tab_editor, 'Editor', 'Corta trechos da música, Fade In, Fade Out e altera tonalidade.')
            self._build_placeholder_body(self.tab_editor, 'Editor simples para cortes, fades e ajustes de tom.')

    def _build_documentos_tab(self):
        try:
            documentos.attach(self.tab_documentos)
        except Exception:
            self._build_header(self.tab_documentos, 'Documentos', 'Conversor de PDF, Word, XML, PDF, JSON e Word.')
            self._build_placeholder_body(self.tab_documentos, 'Conversões entre PDF, Word, XML e JSON para fluxos de documentos.')

    def _build_painel_tab(self):
        self._build_header(self.tab_painel, 'Painel', 'Acompanhamento, Logs e Controle do Sistema.')
        grid = ttk.Frame(self.tab_painel)
        grid.pack(fill='both', expand=True, padx=16, pady=(0, 16))
        grid.rowconfigure(0, weight=1)
        grid.rowconfigure(1, weight=1)
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        inspecao = ttk.LabelFrame(grid, text='Inspeção', style='Soft.TLabelframe')
        fila = ttk.LabelFrame(grid, text='Fila', style='Soft.TLabelframe')
        configuracao = ttk.LabelFrame(grid, text='Configuração', style='Soft.TLabelframe')
        ajuda = ttk.LabelFrame(grid, text='Ajuda', style='Soft.TLabelframe')

        inspecao.grid(row=0, column=0, padx=6, pady=6, sticky='nsew')
        fila.grid(row=0, column=1, padx=6, pady=6, sticky='nsew')
        configuracao.grid(row=1, column=0, padx=6, pady=6, sticky='nsew')
        ajuda.grid(row=1, column=1, padx=6, pady=6, sticky='nsew')

        ttk.Label(inspecao, text='Leitura de informações técnicas e status dos módulos.', style='Subtitle.TLabel').pack(anchor='w', padx=8, pady=8)
        ttk.Label(fila, text='Visão geral da fila de tarefas em andamento.', style='Subtitle.TLabel').pack(anchor='w', padx=8, pady=8)
        ttk.Label(configuracao, text='Preferências globais, caminhos e integrações.', style='Subtitle.TLabel').pack(anchor='w', padx=8, pady=8)
        ttk.Label(ajuda, text='Guia rápido, status e suporte interno.', style='Subtitle.TLabel').pack(anchor='w', padx=8, pady=8)

    def _on_close(self):
        if self.master_view and hasattr(self.master_view, 'shutdown_view'):
            try:
                self.master_view.shutdown_view()
            except Exception:
                pass
        self.root.destroy()


def main():
    root = tk.Tk()
    BoxProToolsApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
