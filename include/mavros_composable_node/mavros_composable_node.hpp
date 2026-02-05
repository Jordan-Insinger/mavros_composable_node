#ifndef MAVROS_COMPOSABLE_NODE_HPP
#define MAVROS_COMPOSABLE_NODE_HPP

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"
#include "rclcpp_components/visibility_control.hpp"


namespace mavros_composable_node {

    class MavrosComposableNode : public rclcpp::Node {
        public:
            RCLCPP_COMPONENTS_PUBLIC
            explicit MavrosComposableNode(const rclcpp::NodeOptions & options);
    };

}

#endif