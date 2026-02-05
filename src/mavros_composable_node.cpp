#include <rclcpp_components/register_node_macro.hpp>
#include "mavros_composable_node/mavros_composable_node.hpp"

namespace mavros_composable_node {

    MavrosComposableNode::MavrosComposableNode(const rclcpp::NodeOptions & options)
    : Node("mavros_composable_node", options) {
        RCLCPP_INFO(this->get_logger(), "Mavros Composable Node Initialized.");
    }

}

RCLCPP_COMPONENTS_REGISTER_NODE(mavros_composable_node::MavrosComposableNode)