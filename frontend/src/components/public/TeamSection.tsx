/**
 * Team Section Component - Display team members with infinite slider
 */
import { type FC } from 'react'
import { InfiniteSlider } from '@/components/ui/infinite-slider'
import { Linkedin, Mail } from 'lucide-react'

// Dummy team member data
const dummyTeamMembers = [
  {
    id: '1',
    name: 'Sarah Johnson',
    role: 'Senior QA Engineer',
    image: 'https://randomuser.me/api/portraits/women/1.jpg',
    linkedin: 'https://linkedin.com',
    email: 'sarah.johnson@evoketech.com'
  },
  {
    id: '2',
    name: 'Michael Chen',
    role: 'QA Team Lead',
    image: 'https://randomuser.me/api/portraits/men/2.jpg',
    linkedin: 'https://linkedin.com',
    email: 'michael.chen@evoketech.com'
  },
  {
    id: '3',
    name: 'Emily Davis',
    role: 'Automation Engineer',
    image: 'https://randomuser.me/api/portraits/women/3.jpg',
    linkedin: 'https://linkedin.com',
    email: 'emily.davis@evoketech.com'
  },
  {
    id: '4',
    name: 'David Rodriguez',
    role: 'Performance Tester',
    image: 'https://randomuser.me/api/portraits/men/4.jpg',
    linkedin: 'https://linkedin.com',
    email: 'david.rodriguez@evoketech.com'
  },
  {
    id: '5',
    name: 'Jessica Lee',
    role: 'QA Analyst',
    image: 'https://randomuser.me/api/portraits/women/5.jpg',
    linkedin: 'https://linkedin.com',
    email: 'jessica.lee@evoketech.com'
  },
  {
    id: '6',
    name: 'James Wilson',
    role: 'Security Tester',
    image: 'https://randomuser.me/api/portraits/men/6.jpg',
    linkedin: 'https://linkedin.com',
    email: 'james.wilson@evoketech.com'
  },
  {
    id: '7',
    name: 'Amanda Taylor',
    role: 'QA Engineer',
    image: 'https://randomuser.me/api/portraits/women/7.jpg',
    linkedin: 'https://linkedin.com',
    email: 'amanda.taylor@evoketech.com'
  },
  {
    id: '8',
    name: 'Robert Martinez',
    role: 'Test Manager',
    image: 'https://randomuser.me/api/portraits/men/8.jpg',
    linkedin: 'https://linkedin.com',
    email: 'robert.martinez@evoketech.com'
  }
]

export const TeamSection: FC = () => {
  return (
    <section id="team" className="py-20 bg-muted/50">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold mb-4">
            Meet Our{' '}
            <span className="bg-clip-text text-transparent bg-gradient-to-r from-primary to-secondary">
              QA Team
            </span>
          </h2>
          <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
            Dedicated professionals committed to delivering exceptional quality assurance services.
          </p>
        </div>

        {/* Team Slider */}
        <InfiniteSlider speed={50} speedOnHover={30} gap={24}>
          {dummyTeamMembers.map((member) => (
            <div
              key={member.id}
              className="group relative flex flex-col items-center w-[200px]"
            >
              {/* Profile Image */}
              <div className="relative mb-4">
                <img
                  src={member.image}
                  alt={member.name}
                  className="aspect-square w-[180px] rounded-lg object-cover shadow-lg group-hover:shadow-xl transition-shadow duration-300"
                />
                {/* Hover Overlay */}
                <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 rounded-lg flex items-end justify-center pb-4 gap-2">
                  <a
                    href={`mailto:${member.email}`}
                    className="p-2 rounded-full bg-white/90 hover:bg-white text-gray-900 transition-colors"
                    aria-label={`Email ${member.name}`}
                  >
                    <Mail className="w-4 h-4" />
                  </a>
                  <a
                    href={member.linkedin}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="p-2 rounded-full bg-white/90 hover:bg-white text-gray-900 transition-colors"
                    aria-label={`LinkedIn profile of ${member.name}`}
                  >
                    <Linkedin className="w-4 h-4" />
                  </a>
                </div>
              </div>

              {/* Member Info */}
              <div className="text-center">
                <h3 className="text-lg font-semibold text-foreground group-hover:text-primary transition-colors">
                  {member.name}
                </h3>
                <p className="text-sm text-muted-foreground mt-1">{member.role}</p>
              </div>
            </div>
          ))}
        </InfiniteSlider>
      </div>
    </section>
  )
}
