import React, { useState, useEffect } from 'react';
import { Card, Row, Col, Statistic, Table, Tag, Button, Modal, message, Tabs } from 'antd';
import { TeamOutlined, CoffeeOutlined, CheckCircleOutlined, ClockCircleOutlined } from '@ant-design/icons';
import axios from 'axios';
import { format } from 'date-fns';
import type { TableColumnsType } from 'antd';

interface User {
  id: number;
  name: string;
  phone: string;
  aadhar: string;
  is_admin: boolean;
}

interface MealSummary {
  total_eating: number;
  veg: number;
  non_veg: number;
}

interface ServiceRequest {
  id: number;
  user_id: number;
  issue: string;
  status: string;
  created_at: string;
}

interface AdminDashboardProps {
  user: User;
}

function AdminDashboard({ user }: AdminDashboardProps) {
  const [mealSummary, setMealSummary] = useState<MealSummary | null>(null);
  const [serviceRequests, setServiceRequests] = useState<ServiceRequest[]>([]);
  const [loading, setLoading] = useState(false);
  const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

  useEffect(() => {
    fetchAdminData();
    const interval = setInterval(fetchAdminData, 60000); // Refresh every minute
    return () => clearInterval(interval);
  }, []);

  const fetchAdminData = async () => {
    try {
      const today = format(new Date(), 'yyyy-MM-dd');
      
      // Fetch meal summary
      const mealResponse = await axios.get(`${API_URL}/api/admin/meal-summary/${today}`);
      setMealSummary(mealResponse.data);

      // Fetch service requests
      const requestsResponse = await axios.get(`${API_URL}/api/service-requests`);
      setServiceRequests(requestsResponse.data);
    } catch (error) {
      console.error('Error fetching admin data:', error);
    }
  };

  const handleCloseRequest = async (requestId: number) => {
    Modal.confirm({
      title: 'Mark as Fixed?',
      content: 'Are you sure you want to close this request?',
      okText: 'Yes',
      cancelText: 'No',
      onOk: async () => {
        setLoading(true);
        try {
          await axios.put(`${API_URL}/api/service-requests/${requestId}`, {
            status: 'Fixed',
          });
          message.success('Request closed successfully');
          fetchAdminData();
        } catch (error) {
          message.error('Failed to close request');
          console.error(error);
        } finally {
          setLoading(false);
        }
      },
    });
  };

  const columns: TableColumnsType<ServiceRequest> = [
    {
      title: 'ID',
      dataIndex: 'id',
      key: 'id',
      width: 50,
    },
    {
      title: 'Issue',
      dataIndex: 'issue',
      key: 'issue',
    },
    {
      title: 'User ID',
      dataIndex: 'user_id',
      key: 'user_id',
    },
    {
      title: 'Status',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => (
        <Tag icon={status === 'Fixed' ? <CheckCircleOutlined /> : <ClockCircleOutlined />} color={status === 'Fixed' ? 'green' : 'orange'}>
          {status}
        </Tag>
      ),
    },
    {
      title: 'Date',
      dataIndex: 'created_at',
      key: 'created_at',
      render: (date: string) => new Date(date).toLocaleDateString(),
    },
    {
      title: 'Action',
      key: 'action',
      render: (_, record: ServiceRequest) => {
        if (record.status === 'Fixed') return <span>-</span>;
        return (
          <Button
            type="primary"
            size="small"
            onClick={() => handleCloseRequest(record.id)}
            loading={loading}
          >
            Close
          </Button>
        );
      },
    },
  ];

  return (
    <div>
      <Card title="Admin Dashboard" style={{ marginBottom: '20px' }}>
        <p>Welcome, {user.name} (Admin)</p>
      </Card>

      <Row gutter={16} style={{ marginBottom: '20px' }}>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Total Eating Today"
              value={mealSummary?.total_eating || 0}
              prefix={<TeamOutlined />}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Vegetarian"
              value={mealSummary?.veg || 0}
              prefix={<CoffeeOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Non-Vegetarian"
              value={mealSummary?.non_veg || 0}
              prefix={<CoffeeOutlined />}
              valueStyle={{ color: '#f5222d' }}
            />
          </Card>
        </Col>
      </Row>

      <Tabs
        defaultActiveKey="1"
        items={[
          {
            key: '1',
            label: 'Service Requests',
            children: (
              <Table
                dataSource={serviceRequests}
                columns={columns}
                rowKey="id"
                pagination={{ pageSize: 10 }}
              />
            ),
          },
          {
            key: '2',
            label: 'Food Inventory',
            children: (
              <Card>
                <Row gutter={16}>
                  <Col xs={24} sm={12}>
                    <Card style={{ background: '#f6ffed', borderLeft: '4px solid #52c41a' }}>
                      <div style={{ fontSize: '32px', marginBottom: '10px' }}>🥬</div>
                      <h3>Vegetarian Meals</h3>
                      <p style={{ fontSize: '24px', color: '#52c41a', fontWeight: 'bold' }}>
                        {mealSummary?.veg || 0}
                      </p>
                      <p style={{ color: '#666' }}>Portions needed today</p>
                    </Card>
                  </Col>
                  <Col xs={24} sm={12}>
                    <Card style={{ background: '#fff1f0', borderLeft: '4px solid #f5222d' }}>
                      <div style={{ fontSize: '32px', marginBottom: '10px' }}>🍖</div>
                      <h3>Non-Vegetarian Meals</h3>
                      <p style={{ fontSize: '24px', color: '#f5222d', fontWeight: 'bold' }}>
                        {mealSummary?.non_veg || 0}
                      </p>
                      <p style={{ color: '#666' }}>Portions needed today</p>
                    </Card>
                  </Col>
                </Row>
              </Card>
            ),
          },
        ]}
      />
    </div>
  );
}

export default AdminDashboard;
