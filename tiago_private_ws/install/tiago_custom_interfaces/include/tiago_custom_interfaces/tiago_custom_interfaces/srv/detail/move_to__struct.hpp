// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from tiago_custom_interfaces:srv/MoveTo.idl
// generated code does not contain a copyright notice

#ifndef TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__STRUCT_HPP_
#define TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'goal'
#include "geometry_msgs/msg/detail/pose_stamped__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__tiago_custom_interfaces__srv__MoveTo_Request __attribute__((deprecated))
#else
# define DEPRECATED__tiago_custom_interfaces__srv__MoveTo_Request __declspec(deprecated)
#endif

namespace tiago_custom_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct MoveTo_Request_
{
  using Type = MoveTo_Request_<ContainerAllocator>;

  explicit MoveTo_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal(_init)
  {
    (void)_init;
  }

  explicit MoveTo_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _q_start_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _q_start_type q_start;
  using _goal_type =
    geometry_msgs::msg::PoseStamped_<ContainerAllocator>;
  _goal_type goal;

  // setters for named parameter idiom
  Type & set__q_start(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->q_start = _arg;
    return *this;
  }
  Type & set__goal(
    const geometry_msgs::msg::PoseStamped_<ContainerAllocator> & _arg)
  {
    this->goal = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__tiago_custom_interfaces__srv__MoveTo_Request
    std::shared_ptr<tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__tiago_custom_interfaces__srv__MoveTo_Request
    std::shared_ptr<tiago_custom_interfaces::srv::MoveTo_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveTo_Request_ & other) const
  {
    if (this->q_start != other.q_start) {
      return false;
    }
    if (this->goal != other.goal) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveTo_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveTo_Request_

// alias to use template instance with default allocator
using MoveTo_Request =
  tiago_custom_interfaces::srv::MoveTo_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace tiago_custom_interfaces


#ifndef _WIN32
# define DEPRECATED__tiago_custom_interfaces__srv__MoveTo_Response __attribute__((deprecated))
#else
# define DEPRECATED__tiago_custom_interfaces__srv__MoveTo_Response __declspec(deprecated)
#endif

namespace tiago_custom_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct MoveTo_Response_
{
  using Type = MoveTo_Response_<ContainerAllocator>;

  explicit MoveTo_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
    }
  }

  explicit MoveTo_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;

  // setters for named parameter idiom
  Type & set__success(
    const bool & _arg)
  {
    this->success = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__tiago_custom_interfaces__srv__MoveTo_Response
    std::shared_ptr<tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__tiago_custom_interfaces__srv__MoveTo_Response
    std::shared_ptr<tiago_custom_interfaces::srv::MoveTo_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveTo_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveTo_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveTo_Response_

// alias to use template instance with default allocator
using MoveTo_Response =
  tiago_custom_interfaces::srv::MoveTo_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace tiago_custom_interfaces

namespace tiago_custom_interfaces
{

namespace srv
{

struct MoveTo
{
  using Request = tiago_custom_interfaces::srv::MoveTo_Request;
  using Response = tiago_custom_interfaces::srv::MoveTo_Response;
};

}  // namespace srv

}  // namespace tiago_custom_interfaces

#endif  // TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__STRUCT_HPP_
