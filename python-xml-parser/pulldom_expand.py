from xml.dom.pulldom import START_ELEMENT, parse


def process_group(parent):
    left_eye, right_eye = parent.getElementsByTagName("ellipse")
    print("Left eye:", left_eye.getAttribute("cx"))
    print("Right eye:", right_eye.getAttribute("cx"))


event_stream = parse("smiley.svg")
for event, node in event_stream:
    if event == START_ELEMENT:
        if node.tagName == "g":
            event_stream.expandNode(node)
            process_group(node)
