package com.sensores;

import com.rabbitmq.client.ConnectionFactory;
import com.rabbitmq.client.Connection;
import com.rabbitmq.client.Channel;
import java.util.Random;

public class SensorMedia {
    private static final String QUEUE = "sensor.media";

    public static void main(String[] args) throws Exception {
        ConnectionFactory factory = new ConnectionFactory();
        factory.setHost(System.getenv().getOrDefault("RABBIT_HOST", "localhost"));
        factory.setPort(5672);

        Thread.sleep(10000);

        try (Connection connection = factory.newConnection();
             Channel channel = connection.createChannel()) {

            channel.queueDeclare(QUEUE, true, false, false, null);
            Random random = new Random();

            while (true) {
                double temperatura = 20 + random.nextDouble() * 20; // 20–40 °C
                String mensaje = String.format(
                    "{\"sensor\":\"media\",\"temperatura\":%.2f,\"unidad\":\"C\"}", temperatura
                );
                channel.basicPublish("", QUEUE, null, mensaje.getBytes());
                System.out.println("[MEDIA] Enviado: " + mensaje);
                Thread.sleep(2000);
            }
        }
    }
}
