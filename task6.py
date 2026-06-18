from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QLabel,
    QPushButton, QComboBox, QCheckBox, QMenu
)
from PyQt5.QtCore import Qt
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np
import sys

class GraphApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Graph Plotter with Context Menu")
        self.setGeometry(100, 100, 700, 600)

        self.lines = []  # Store all plotted lines

        # Inputs
        self.xi_input = QLineEdit()
        self.dx_input = QLineEdit()
        self.xf_input = QLineEdit()
        self.xi_input.setPlaceholderText("xi")
        self.dx_input.setPlaceholderText("dx")
        self.xf_input.setPlaceholderText("xf")

        # Function select
        self.function_select = QComboBox()
        self.function_select.addItems(["2x", "sin(x)", "cos(x)"])

        # Hold checkbox
        self.hold_checkbox = QCheckBox("Hold On")

        # Plot button
        self.plot_button = QPushButton("Plot")
        self.plot_button.clicked.connect(self.plot_graph)

        # Matplotlib canvas
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.canvas.mpl_connect("button_press_event", self.on_plot_right_click)

        # Layouts
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.xi_input)
        input_layout.addWidget(self.dx_input)
        input_layout.addWidget(self.xf_input)

        options_layout = QHBoxLayout()
        options_layout.addWidget(QLabel("Y ="))
        options_layout.addWidget(self.function_select)
        options_layout.addWidget(self.hold_checkbox)
        options_layout.addWidget(self.plot_button)

        main_layout = QVBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addLayout(options_layout)
        main_layout.addWidget(self.canvas)

        self.setLayout(main_layout)

    def plot_graph(self):
        try:
            xi = float(self.xi_input.text())
            dx = float(self.dx_input.text())
            xf = float(self.xf_input.text())

            x = np.arange(xi, xf, dx)
            func = self.function_select.currentText()

            if func == "2x":
                y = 2 * x
            elif func == "sin(x)":
                y = np.sin(x)
            elif func == "cos(x)":
                y = np.cos(x)

            if not self.hold_checkbox.isChecked():
                self.figure.clear()
                self.lines = []

            ax = self.figure.gca()
            line, = ax.plot(x, y, label=func)
            self.lines.append(line)

            ax.set_title("Your Graph")
            ax.set_xlabel("x")
            ax.set_ylabel("y")
            ax.legend()
            self.canvas.draw()
        except Exception as e:
            print("Error:", e)

    def on_plot_right_click(self, event):
        if event.button == 3:  # Right-click
            clicked_line = None
            for line in self.lines:
                contains, _ = line.contains(event)
                if contains:
                    clicked_line = line
                    break

            if clicked_line:
                menu = QMenu(self)

                delete_action = menu.addAction("Delete Line")

                filter_menu = menu.addMenu("Filter")
                thicker_action = filter_menu.addAction("Thicker Line")
                dotted_action = filter_menu.addAction("Dotted Line")
                red_action = filter_menu.addAction("Make Line Red")

                action = menu.exec_(self.mapToGlobal(self.canvas.mapFromGlobal(event.guiEvent.globalPos())))

                if action == delete_action:
                    clicked_line.remove()
                    self.lines.remove(clicked_line)

                    ax = self.figure.gca()
                    ax.legend()  # Update legend
                    ax.relim()   # Recalculate limits
                    ax.autoscale_view()  # Adjust axis
                    self.canvas.draw()

                elif action == thicker_action:
                    clicked_line.set_linewidth(3)
                    self.canvas.draw()

                elif action == dotted_action:
                    clicked_line.set_linestyle('--')
                    self.canvas.draw()

                elif action == red_action:
                    clicked_line.set_color('red')
                    self.canvas.draw()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphApp()
    window.show()
    sys.exit(app.exec_())









