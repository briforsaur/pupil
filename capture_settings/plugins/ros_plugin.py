from plugin import Plugin
from pyglui import ui

class ROSPlugin(Plugin):

    def __init__(self, g_pool, **kw_args):
        super().__init__(g_pool)
        self.uniqueness = "by_class"
        self.order = 0.99
        self.icon_chr = "ROS"
        self.ros_active = False

    def init_ui(self):
        self.add_menu()
        self.ros_menu_btns = {
            'start': ui.Button("Start ROS node", lambda: self.init_ros_node()),
            'stop': ui.Button("Stop ROS node", lambda: self.stop_ros_node()),
        }
        for button in self.ros_menu_btns.values():
            self.menu.append(button)


    def cleanup(self):
        self.stop_ros_node()

    def recent_events(self, events):
        #print(len(events["pupil"]))
        pass

    def init_ros_node(self):
        print("ROS node started")
        self.ros_active = True

    def stop_ros_node(self):
        if self.ros_active:
            print("ROS node stopped")
        else:
            print("No ROS node running")
        self.ros_active = False
