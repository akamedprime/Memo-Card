from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QPushButton, QLabel)
app = QApplication([])
window = QWidget()
window.setWindowTitle('Memo Card')
btn_OK = QPushButton('Answer') # answer button
lb_Question = QLabel('What is The Name of Our Galaxy?') # your question
RadioGroupBox = QGroupBox("Answer option") # group on the screen for radio buttons with answers
rbtn_1 = QRadioButton('Andromeda')
rbtn_2 = QRadioButton('Sombrero')
rbtn_3 = QRadioButton('Triangulum')
rbtn_4 = QRadioButton('Milky Way')
rbtn_5 = QRadioButton('Sunflower')
rbtn_6 = QRadioButton('Centaurus A')
layout_ans1 = QHBoxLayout()   
layout_ans2 = QVBoxLayout() # the vertical ones will be inside the horizontal ones
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(rbtn_1) # two answers in the first column
layout_ans2.addWidget(rbtn_2)
layout_ans2.addWidget(rbtn_3) # two answers in the second column
layout_ans3.addWidget(rbtn_4)
layout_ans3.addWidget(rbtn_5)
layout_ans3.addWidget(rbtn_6)
layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3) # columns are in the same line
RadioGroupBox.setLayout(layout_ans1) # â€œpanelâ€œ with answer options is ready
# Now letâ€™s put the lines weâ€™ve created one under one another:
layout_card = QVBoxLayout()
layout_card.addWidget(lb_Question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
layout_card.addWidget(RadioGroupBox)
layout_card.addWidget(btn_OK, stretch=2)
window.setLayout(layout_card)
window.show()
app.exec()