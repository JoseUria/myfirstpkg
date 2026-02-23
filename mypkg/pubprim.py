import rclpy
from rclpy.node import Node  # libreria nodo desde ross

from std_msgs.msg import String  # solo voy a publicar mensajes de texto


class MyPublisher(Node):  # esto es herencia, estoy heredando node para poder usarlo en esta clase

    def __init__(self):
        super().__init__('mi_nodo_clases')
        self.publisher_ = self.create_publisher(String, 'joseu', 10)  # tipo mensaje, nombre topico y wikisize
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 2  # empezamos desde el primer número primo

    def es_primo(self, numero):
        if numero < 2:
            return False
        for n in range(2, int(numero ** 0.5) + 1):
            if numero % n == 0:
                return False
        return True

    def timer_callback(self):  # se activa cada 0.5 seg
        msg = String()

        while not self.es_primo(self.i):
            self.i += 1

        msg.data = f'{self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)

        self.i += 1


def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MyPublisher()

    rclpy.spin(minimal_publisher)  # ejecutar nodo de forma infinita

    minimal_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()