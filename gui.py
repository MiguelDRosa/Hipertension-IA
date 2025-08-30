import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QWidget,QPushButton, QLabel, QLineEdit, QMessageBox, QGroupBox, QFormLayout, QFrame, QTabWidget
from PyQt6.QtGui import QFont, QIcon, QPixmap, QColor, QLinearGradient, QPainter
from PyQt6.QtCore import Qt
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from test1 import RegresionPresionArterial

class GradientWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        gradient = QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QColor(30, 50, 90))
        gradient.setColorAt(1, QColor(15, 25, 45))   
        painter.fillRect(self.rect(), gradient)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HipertensionAI")
        self.setWindowIcon(QIcon("logo2.png"))
        self.resize(1000, 700)
        
        self.modelo = RegresionPresionArterial()
        self.modelo.read_data()
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Panel izquierdo
        left_panel = GradientWidget()
        left_panel.setFixedWidth(300)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(20, 20, 20, 20)
        left_layout.setSpacing(20)

        logo_label = QLabel()
        logo_pixmap = QPixmap("logo2.png").scaled(100, 100, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        logo_label.setPixmap(logo_pixmap)
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        title_label = QLabel("HipertensionAI")
        title_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("color: #FFFFFF;")
        
        left_layout.addWidget(logo_label)
        left_layout.addWidget(title_label)
        
        info_group = QGroupBox("Información del Sistema")
        info_group.setStyleSheet("""
            QGroupBox {
                color: #FFFFFF;
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 20px;
            }
            QGroupBox::title {
                color: #FFFFFF;
                subcontrol-origin: margin;
                left: 10px;
            }
        """)
        info_text = QLabel("""
        <p style='color: rgba(255, 255, 255, 0.8);'>
        Este programa predice el riesgo de hipertensión arterial basado en valores de presión sistólica.
        </p>
        <p style='color: white; font-weight: bold; margin-top: 15px;'>Instrucciones:</p>
        <ol style='color: rgba(255, 255, 255, 0.8);'>
            <li>Entrene el modelo</li>
            <li>Vea la gráfica</li>
            <li>Digite su presión</li>
            <li>Mire su predicción</li>
        </ol>
        """)
        info_text.setWordWrap(True)
        info_group.setLayout(QVBoxLayout())
        info_group.layout().addWidget(info_text)
        left_layout.addWidget(info_group)
        
        control_group = QGroupBox("Controles")
        control_group.setStyleSheet(info_group.styleSheet())
        control_layout = QVBoxLayout(control_group)
        
        button_style = """
            QPushButton {
                background-color: #FC4655;
                color: white;
                border: none;
                padding: 12px;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #E03E4C; }
            QPushButton:pressed { background-color: #C53642; }
            QPushButton:disabled { background-color: #A0A0A0; }
        """
        
        self.train_btn = QPushButton("Entrenar Modelo")
        self.train_btn.clicked.connect(self.entrenar_modelo)
        self.train_btn.setStyleSheet(button_style)
        
        self.graph_btn = QPushButton("Mostrar Gráfica")
        self.graph_btn.clicked.connect(self.mostrar_grafica)
        self.graph_btn.setEnabled(False)
        self.graph_btn.setStyleSheet(button_style)
        
        control_layout.addWidget(self.train_btn)
        control_layout.addWidget(self.graph_btn)
        control_layout.addWidget(QFrame(frameShape=QFrame.Shape.HLine, frameShadow=QFrame.Shadow.Sunken, 
                                     styleSheet="color: rgba(255, 255, 255, 0.2);"))
        
        form_group = QGroupBox("Predicción de Riesgo")
        form_group.setStyleSheet(info_group.styleSheet())
        form_layout = QFormLayout(form_group)
        
        self.pressure_input = QLineEdit(placeholderText="Ej: 120")
        self.pressure_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(255, 255, 255, 0.1);
                color: #FFFFFF;
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 4px;
                padding: 8px;
            }
            QLineEdit:focus { border: 1px solid #FC4655; }
        """)
        
        self.predict_btn = QPushButton("Calcular Riesgo")
        self.predict_btn.clicked.connect(self.predecir_riesgo)
        self.predict_btn.setEnabled(False)
        self.predict_btn.setStyleSheet(button_style)
        

        pressure_label = QLabel("Presión Sistólica:")
        pressure_label.setStyleSheet("color: white;")
        form_layout.addRow(pressure_label, self.pressure_input)
        form_layout.addRow(self.predict_btn)
        control_layout.addWidget(form_group)
        left_layout.addWidget(control_group)
        left_layout.addStretch()
        
        # panel derecho
        right_panel = QWidget(styleSheet="background-color: #FFFFFF;")
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(30, 30, 30, 30)
        
        self.tab_widget = QTabWidget(styleSheet="""
            QTabWidget::pane { border: none; background: white; border-radius: 8px; }
            QTabBar::tab {
                background: #FFFFFF;
                padding: 10px 20px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                color: #2c3e50;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background: white;
                border-bottom: 3px solid #FC4655;
            }
            QTabBar::tab:hover { background: #F0F0F0; }
        """)
        
        # Pestaña de grfica
        graph_tab = QWidget()
        self.figure = plt.figure(facecolor='none')
        self.canvas = FigureCanvas(self.figure)
        graph_tab.setLayout(QVBoxLayout())
        graph_tab.layout().addWidget(self.canvas)
        
        #pestaña de resultados
        result_tab = QWidget()
        result_layout = QVBoxLayout(result_tab)
        
        self.result_text = QLabel(alignment=Qt.AlignmentFlag.AlignCenter, wordWrap=True)
        self.recommendation = QLabel(alignment=Qt.AlignmentFlag.AlignCenter, wordWrap=True,
                                    styleSheet="""
            background-color: #f7f7f7;
            padding: 15px;
            border-radius: 5px;
            border-left: 4px solid #FC4655;
        """)
        
        result_layout.addWidget(QLabel("Resultado de la Predicción", 
                                     font=QFont("Arial", 18, QFont.Weight.Bold),
                                     alignment=Qt.AlignmentFlag.AlignCenter,
                                     styleSheet="color: #2c3e50;"))
        result_layout.addWidget(self.result_text)
        result_layout.addWidget(self.recommendation)
        result_layout.addStretch()
        
        self.tab_widget.addTab(graph_tab, "Gráfica de Riesgo")
        self.tab_widget.addTab(result_tab, "Resultados")
        right_layout.addWidget(self.tab_widget)
        
        main_layout.addWidget(left_panel)
        main_layout.addWidget(right_panel)
        self.update_ui_state()
    
    def update_ui_state(self):
        model_trained = hasattr(self.modelo, 'modelo') and self.modelo.modelo is not None
        self.graph_btn.setEnabled(model_trained)
        self.predict_btn.setEnabled(model_trained)
    
    def entrenar_modelo(self):
        self.train_btn.setEnabled(False)
        try:
            self.modelo.entrenar_modelos()
            self.update_ui_state()
            QMessageBox.information(self, "Éxito", "Modelo entrenado exitosamente.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al entrenar:\n{str(e)}")
        self.train_btn.setEnabled(True)
    
    def mostrar_grafica(self):
        try:
            self.figure.clear()
            self.modelo.graficar()
            self.canvas.draw()
            self.tab_widget.setCurrentIndex(0)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al graficar:\n{str(e)}")
    
    def predecir_riesgo(self):
        try:
            presion_input = int(self.pressure_input.text())
            proba = self.modelo.modelo.predict_proba([[presion_input]])[0][1]
            porcentaje = round(proba * 100, 2)
            
            if proba < 0.3:
                nivel, color = "bajo", "#4CAF50"
                recomendacion = "Riesgo bajo. Mantenga hábitos saludables."
            elif proba < 0.7:
                nivel, color = "moderado", "#FFC107"
                recomendacion = "Riesgo moderado. Considere consultar a un especialista."
            else:
                nivel, color = "alto", "#F44336"
                recomendacion = "Riesgo alto. Consulte urgentemente con un médico."
            
            self.result_text.setText(f"""
                <p style='font-size:16px; margin-bottom: 10px;'>Para una presión de <b>{presion_input} mmHg</b></p>
                <p style='font-size:24px; margin-bottom: 10px; color:{color}; font-weight:bold;'>{porcentaje}% de riesgo</p>
                <p style='font-size:18px;'>Nivel: <b style='color:{color};'>{nivel.capitalize()}</b></p>
            """)
            self.recommendation.setText(recomendacion)
            self.tab_widget.setCurrentIndex(1)
            
        except ValueError:
            QMessageBox.warning(self, "Error", "Ingrese un valor numérico válido")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error en predicción:\n{str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    palette = app.palette()
    palette.setColor(palette.ColorRole.Window, QColor(255, 255, 255))  
    palette.setColor(palette.ColorRole.Highlight, QColor(252, 70, 85))  
    palette.setColor(palette.ColorRole.HighlightedText, Qt.GlobalColor.white)
    app.setPalette(palette)
    
    window = MainWindow()
    window.show()
    sys.exit(app.exec())